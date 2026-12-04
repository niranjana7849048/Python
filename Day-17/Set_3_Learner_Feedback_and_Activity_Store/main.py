
import os
import time
import pyodbc
import pymongo

from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from pymongo import MongoClient, ASCENDING
from pymongo.errors import (
    ConnectionFailure,
    ServerSelectionTimeoutError,
    NetworkTimeout,
    PyMongoError
)


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

SQL_CONNECTION_STRING = os.getenv(
    "LEARNER_SQL_CONNECTION_STRING"
)

MONGO_URI = os.getenv("MONGODB_URI")

DATABASE_NAME = "LearnerActivityDB"

MAX_RETRIES = 3


# --------------------------------------------------
# CUSTOM EXCEPTION
# --------------------------------------------------

class RepositoryConnectionError(Exception):
    pass


# --------------------------------------------------
# SQL SERVER CONNECTION
# --------------------------------------------------

@contextmanager
def get_sql_connection():

    if not SQL_CONNECTION_STRING:
        raise RepositoryConnectionError(
            "SQL connection configuration is missing."
        )

    connection = None

    try:
        connection = pyodbc.connect(
            SQL_CONNECTION_STRING,
            timeout=5,
            autocommit=False
        )

        yield connection

        connection.commit()

    except Exception:
        if connection is not None:
            connection.rollback()
        raise

    finally:
        if connection is not None:
            connection.close()


# --------------------------------------------------
# MONGODB CONNECTION
# --------------------------------------------------

def create_mongo_client():

    if not MONGO_URI:
        raise RepositoryConnectionError(
            "MongoDB connection configuration is missing."
        )

    return MongoClient(
        MONGO_URI,
        serverSelectionTimeoutMS=5000,
        connectTimeoutMS=5000,
        socketTimeoutMS=5000,
        retryReads=True,
        retryWrites=True
    )


mongo_client = create_mongo_client()

mongo_database = mongo_client[DATABASE_NAME]

feedback_collection = mongo_database["feedback"]

activity_collection = mongo_database["activity_logs"]


# --------------------------------------------------
# RETRY HELPER
# --------------------------------------------------

def retry_read(operation, description):

    last_error = None

    for attempt in range(1, MAX_RETRIES + 1):

        try:
            return operation()

        except (
            ConnectionFailure,
            ServerSelectionTimeoutError,
            NetworkTimeout
        ) as error:

            last_error = error

            if attempt < MAX_RETRIES:
                time.sleep(attempt)

    raise RepositoryConnectionError(
        f"{description} failed after {MAX_RETRIES} attempts."
    ) from last_error


# --------------------------------------------------
# FEEDBACK REPOSITORY
# --------------------------------------------------

class FeedbackRepository:

    def __init__(self):
        self.collection = feedback_collection
        self.activity = activity_collection

    def create_indexes(self):

        # One feedback document per learner and course.
        self.collection.create_index(
            [
                ("learner_id", ASCENDING),
                ("course_id", ASCENDING)
            ],
            unique=True,
            name="unique_learner_course_feedback"
        )

        # Each activity event must have a unique event ID.
        self.activity.create_index(
            [("event_id", ASCENDING)],
            unique=True,
            name="unique_activity_event"
        )

        # Automatically expire activity logs after 30 days.
        self.activity.create_index(
            [("created_at", ASCENDING)],
            expireAfterSeconds=30 * 24 * 60 * 60,
            name="activity_ttl_index"
        )

    def insert_feedback(
        self,
        learner_id,
        course_id,
        rating,
        comment
    ):

        if not 1 <= rating <= 5:
            raise ValueError("Rating must be between 1 and 5.")

        document = {
            "learner_id": learner_id,
            "course_id": course_id,
            "rating": rating,
            "comment": comment,
            "created_at": datetime.now(timezone.utc)
        }

        return self.collection.insert_one(document).inserted_id

    def find_feedback(self, learner_id):

        return retry_read(
            lambda: list(
                self.collection.find(
                    {"learner_id": learner_id},
                    {
                        "_id": 0,
                        "learner_id": 1,
                        "course_id": 1,
                        "rating": 1,
                        "comment": 1
                    }
                )
            ),
            "Feedback retrieval"
        )

    def find_by_course(self, course_id):

        return retry_read(
            lambda: list(
                self.collection.find(
                    {"course_id": course_id},
                    {"_id": 0}
                )
            ),
            "Course feedback retrieval"
        )

    def update_feedback(self, learner_id, course_id, new_comment):

        result = self.collection.update_one(
            {
                "learner_id": learner_id,
                "course_id": course_id
            },
            {
                "$set": {
                    "comment": new_comment,
                    "updated_at": datetime.now(timezone.utc)
                }
            }
        )

        return result.modified_count > 0

    def delete_feedback(self, learner_id, course_id):

        result = self.collection.delete_one(
            {
                "learner_id": learner_id,
                "course_id": course_id
            }
        )

        return result.deleted_count > 0

    def log_activity(self, event_id, learner_id, activity):

        document = {
            "event_id": event_id,
            "learner_id": learner_id,
            "activity": activity,
            "created_at": datetime.now(timezone.utc)
        }

        return self.activity.insert_one(document).inserted_id


# --------------------------------------------------
# LEARNER DAO
# --------------------------------------------------

class LearnerDAO:

    def get_progress(self, learner_id):

        with get_sql_connection() as connection:

            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    SELECT
                        LearnerID,
                        LearnerName,
                        Email,
                        EnrollmentID,
                        CourseName,
                        EnrollmentDate,
                        CompletionPercentage
                    FROM dbo.vw_learner_progress
                    WHERE LearnerID = ?
                    ORDER BY EnrollmentID
                    """,
                    learner_id
                )

                columns = [
                    column[0]
                    for column in cursor.description
                ]

                return [
                    dict(zip(columns, row))
                    for row in cursor.fetchall()
                ]

            finally:
                cursor.close()


# --------------------------------------------------
# COMBINED LEARNER SERVICE
# --------------------------------------------------

class LearnerService:

    def __init__(self):
        self.learner_dao = LearnerDAO()
        self.feedback_repository = FeedbackRepository()

    def get_learner_details(self, learner_id):

        progress = self.learner_dao.get_progress(learner_id)

        feedback = self.feedback_repository.find_feedback(
            learner_id
        )

        learner_name = (
            progress[0]["LearnerName"]
            if progress
            else None
        )

        return {
            "learner_id": learner_id,
            "learner_name": learner_name,
            "progress": progress,
            "feedback": feedback
        }


# --------------------------------------------------
# SAMPLE FEEDBACK DATA
# --------------------------------------------------

def insert_sample_feedback(repository):

    sample_feedback = [
        (1, "PY101", 5, "Excellent Python course"),
        (2, "PY101", 4, "Good explanations"),
        (3, "MDB101", 5, "Useful MongoDB lessons")
    ]

    for learner_id, course_id, rating, comment in sample_feedback:

        try:
            repository.insert_feedback(
                learner_id,
                course_id,
                rating,
                comment
            )

        except pymongo.errors.DuplicateKeyError:
            print(
                "Feedback already exists:",
                learner_id,
                course_id
            )


# --------------------------------------------------
# CONCURRENT FEEDBACK LOADING
# --------------------------------------------------

def load_feedback(repository, learner_id):

    return repository.find_feedback(learner_id)


def demonstrate_concurrent_feedback(repository):

    print("\nCONCURRENT FEEDBACK LOADING")

    learner_ids = list(range(1, 51))

    start = time.perf_counter()

    sequential_results = [
        load_feedback(repository, learner_id)
        for learner_id in learner_ids
    ]

    sequential_time = time.perf_counter() - start

    start = time.perf_counter()

    concurrent_results = []

    with ThreadPoolExecutor(max_workers=10) as executor:

        futures = [
            executor.submit(
                load_feedback,
                repository,
                learner_id
            )
            for learner_id in learner_ids
        ]

        for future in as_completed(futures):
            concurrent_results.append(future.result())

    concurrent_time = time.perf_counter() - start

    print("Learners requested:", len(learner_ids))

    print(
        "Sequential time:",
        round(sequential_time, 4),
        "seconds"
    )

    print(
        "Concurrent time:",
        round(concurrent_time, 4),
        "seconds"
    )

    if concurrent_time > 0:
        print(
            "Speedup:",
            round(sequential_time / concurrent_time, 2),
            "x"
        )

    print(
        "Concurrent results:",
        len(concurrent_results)
    )


# --------------------------------------------------
# CRUD DEMONSTRATION
# --------------------------------------------------

def demonstrate_feedback_crud(repository):

    print("\nFEEDBACK CRUD OPERATIONS")

    try:
        repository.insert_feedback(
            10,
            "SQL101",
            5,
            "Very useful course"
        )

        print("Feedback inserted")

    except pymongo.errors.DuplicateKeyError:
        print("Feedback already exists")

    print(
        "Retrieved feedback:",
        repository.find_feedback(10)
    )

    updated = repository.update_feedback(
        10,
        "SQL101",
        "Updated course feedback"
    )

    print("Feedback updated:", updated)

    deleted = repository.delete_feedback(
        10,
        "SQL101"
    )

    print("Feedback deleted:", deleted)


# --------------------------------------------------
# ACTIVITY LOG DEMONSTRATION
# --------------------------------------------------

def demonstrate_activity_log(repository):

    print("\nACTIVITY LOG")

    try:
        repository.log_activity(
            "EVENT-1001",
            1,
            "Completed Python lesson"
        )

        print("Activity inserted")

    except pymongo.errors.DuplicateKeyError:
        print("Activity event already exists")


# --------------------------------------------------
# COMBINED SERVICE DEMONSTRATION
# --------------------------------------------------

def demonstrate_combined_service():

    print("\nCOMBINED SQL AND MONGODB SERVICE")

    service = LearnerService()

    result = service.get_learner_details(1)

    print("Learner ID:", result["learner_id"])
    print("Learner name:", result["learner_name"])
    print("Progress records:", len(result["progress"]))
    print("Feedback records:", len(result["feedback"]))


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    repository = FeedbackRepository()

    try:
        # Check MongoDB connectivity.
        retry_read(
            lambda: mongo_client.admin.command("ping"),
            "MongoDB connection"
        )

        print("MongoDB connection successful")

        repository.create_indexes()
        print("MongoDB indexes created")

        insert_sample_feedback(repository)

        demonstrate_feedback_crud(repository)
        demonstrate_activity_log(repository)

        demonstrate_combined_service()

        demonstrate_concurrent_feedback(repository)

    except (
        RepositoryConnectionError,
        pyodbc.Error,
        PyMongoError,
        ValueError
    ) as error:

        print("Application error:", error)

    finally:
        mongo_client.close()


if __name__ == "__main__":
    main()
