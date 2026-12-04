
# Design Notes – Learner Feedback and Activity Store

## 1. Business Requirement

The learning platform uses two databases:

- SQL Server stores structured learner and course enrolment information.
- MongoDB stores flexible feedback documents and activity logs.

The application combines information from both databases when learner details are requested.

## 2. FeedbackRepository

FeedbackRepository manages MongoDB feedback operations.

| Method | MongoDB operation | Responsibility |
|---|---|---|
| insert_feedback() | insert_one() | Adds feedback |
| find_feedback() | find() | Retrieves learner feedback |
| find_by_course() | find() | Retrieves course feedback |
| update_feedback() | update_one() | Updates feedback |
| delete_feedback() | delete_one() | Deletes feedback |
| log_activity() | insert_one() | Records learner activity |

The find operations use filters and projections.

A projection selects only the required fields instead of returning the complete document.

## 3. LearnerDAO

LearnerDAO accesses SQL Server using pyodbc.

It reads learner information from:

    dbo.vw_learner_progress

The view combines learner and enrolment records.

Parameterized queries prevent SQL injection.

## 4. Combining SQL Server and MongoDB

LearnerService combines:

- Learner progress from SQL Server.
- Learner feedback from MongoDB.

The service returns one Python dictionary containing both datasets.

This allows the application to display learner progress and feedback together.

## 5. Unique Index

The feedback collection has a compound unique index on:

    learner_id
    course_id

This prevents a learner from submitting multiple feedback documents for the same course.

The activity collection has a unique index on event_id.

This prevents duplicate activity event identifiers.

## 6. TTL Index

TTL stands for Time To Live.

The activity_logs collection uses:

    expireAfterSeconds = 2592000

This is equivalent to 30 days.

MongoDB automatically removes expired activity records.

TTL deletion is performed by MongoDB's background process, so records may remain briefly after their expiration time.

TTL indexes are useful for temporary data such as:

- Session records.
- Temporary activity logs.
- Expiring event information.

## 7. Concurrent Feedback Loading

ThreadPoolExecutor retrieves feedback for 50 learners.

The example compares:

- Sequential retrieval.
- Concurrent retrieval using 10 worker threads.

MongoClient is designed to be thread-safe, so the same MongoClient instance can be shared across threads.

PyMongo manages its own connection pool.

Concurrent operations can improve performance when database requests spend time waiting for network responses.

The actual improvement depends on network latency, database load and connection pool configuration.

## 8. Connection Failure Handling

MongoClient uses:

- serverSelectionTimeoutMS
- connectTimeoutMS
- socketTimeoutMS

These settings limit how long the application waits for database operations.

The retry_read() helper retries transient connection and timeout failures.

After the maximum retry count, it raises RepositoryConnectionError.

Connection strings and passwords must never be printed in application logs.

## 9. SQL Server Versus MongoDB

| Feature | SQL Server | MongoDB |
|---|---|---|
| Data model | Relational tables | BSON documents |
| Schema | Structured schema | Flexible document structure |
| Relationships | Primary and foreign keys | Embedded or referenced documents |
| Transactions | ACID transactions | Document-level atomicity and multi-document transactions |
| Best suited for | Learner and enrolment records | Feedback and activity logs |
| Query language | SQL | MongoDB query operators |

## 10. Why Use Both Databases?

SQL Server is suitable for structured enrolment data because relationships and constraints are important.

MongoDB is suitable for feedback and activity records because documents can contain flexible fields.

Using both databases allows each system to handle the type of data it is suited for.

The application layer combines their results when needed.
