
import pymongo

from main import (
    FeedbackRepository,
    LearnerDAO,
    LearnerService,
    mongo_client,
    retry_read,
    RepositoryConnectionError
)


def test_mongodb_connection():

    result = retry_read(
        lambda: mongo_client.admin.command("ping"),
        "MongoDB connection"
    )

    assert result["ok"] == 1

    print("MongoDB connection test passed")


def test_feedback_crud():

    repository = FeedbackRepository()

    learner_id = 9001
    course_id = "TEST101"

    repository.collection.delete_one(
        {
            "learner_id": learner_id,
            "course_id": course_id
        }
    )

    repository.insert_feedback(
        learner_id,
        course_id,
        5,
        "Testing feedback"
    )

    feedback = repository.find_feedback(learner_id)

    assert len(feedback) == 1
    assert feedback[0]["rating"] == 5

    updated = repository.update_feedback(
        learner_id,
        course_id,
        "Updated testing feedback"
    )

    assert updated

    result = repository.find_feedback(learner_id)

    assert result[0]["comment"] == "Updated testing feedback"

    deleted = repository.delete_feedback(
        learner_id,
        course_id
    )

    assert deleted

    print("Feedback CRUD tests passed")


def test_unique_index():

    repository = FeedbackRepository()

    learner_id = 9002
    course_id = "UNIQUE101"

    repository.collection.delete_one(
        {
            "learner_id": learner_id,
            "course_id": course_id
        }
    )

    repository.insert_feedback(
        learner_id,
        course_id,
        4,
        "First feedback"
    )

    try:
        repository.insert_feedback(
            learner_id,
            course_id,
            5,
            "Duplicate feedback"
        )

    except pymongo.errors.DuplicateKeyError:
        print("Unique index test passed")

    else:
        raise AssertionError(
            "Duplicate feedback was accepted."
        )

    finally:
        repository.collection.delete_one(
            {
                "learner_id": learner_id,
                "course_id": course_id
            }
        )


def test_activity_log():

    repository = FeedbackRepository()

    event_id = "TEST-EVENT-9001"

    repository.activity.delete_one(
        {"event_id": event_id}
    )

    repository.log_activity(
        event_id,
        9001,
        "Test activity"
    )

    record = repository.activity.find_one(
        {"event_id": event_id}
    )

    assert record is not None
    assert record["activity"] == "Test activity"

    repository.activity.delete_one(
        {"event_id": event_id}
    )

    print("Activity log test passed")


def test_learner_progress():

    dao = LearnerDAO()

    progress = dao.get_progress(1)

    assert isinstance(progress, list)

    if progress:
        assert progress[0]["LearnerID"] == 1

    print("Learner SQL progress test passed")


def test_combined_service():

    service = LearnerService()

    result = service.get_learner_details(1)

    assert result["learner_id"] == 1
    assert isinstance(result["progress"], list)
    assert isinstance(result["feedback"], list)

    print("Combined SQL and MongoDB test passed")


def run_tests():

    print("RUNNING LEARNER STORE TESTS\n")

    test_mongodb_connection()
    test_feedback_crud()
    test_unique_index()
    test_activity_log()
    test_learner_progress()
    test_combined_service()

    print("\nAll tests passed")


if __name__ == "__main__":

    try:
        run_tests()

    except (
        RepositoryConnectionError,
        pymongo.errors.PyMongoError
    ) as error:

        print("Test execution failed:", error)

    finally:
        mongo_client.close()
