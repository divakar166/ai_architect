# Data Model — LanguageMaster

## Entities & Attributes

### User
| Field         | Type         | Constraints               | Description                                                                 |
|---------------|--------------|---------------------------|-----------------------------------------------------------------------------|
| id            | UUID         | PRIMARY KEY, NOT NULL     | Unique identifier for each user.                                            |
| username      | VARCHAR(50)  | UNIQUE, NOT NULL          | Username chosen by the user.                                                |
| email         | VARCHAR(100) | UNIQUE, NOT NULL          | Email address of the user.                                                  |
| password_hash | VARCHAR(255) | NOT NULL                  | Hashed password for security.                                               |
| role          | ENUM('learner', 'instructor', 'admin') | NOT NULL | Role of the user.                                                           |
| created_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the user was created.                                        |
| updated_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the user was last updated.                                   |

### Course
| Field         | Type         | Constraints               | Description                                                                 |
|---------------|--------------|---------------------------|-----------------------------------------------------------------------------|
| id            | UUID         | PRIMARY KEY, NOT NULL     | Unique identifier for each course.                                            |
| title         | VARCHAR(100) | NOT NULL                  | Title of the course.                                                        |
| description   | TEXT         | NOT NULL                  | Description of the course.                                                    |
| language_id   | UUID         | FOREIGN KEY REFERENCES Language(id), NOT NULL | ID of the language the course is in.                                         |
| instructor_id | UUID         | FOREIGN KEY REFERENCES Instructor(id), NOT NULL | ID of the instructor who created the course.                                 |
| created_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the course was created.                                        |
| updated_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the course was last updated.                                   |

### Lesson
| Field         | Type         | Constraints               | Description                                                                 |
|---------------|--------------|---------------------------|-----------------------------------------------------------------------------|
| id            | UUID         | PRIMARY KEY, NOT NULL     | Unique identifier for each lesson.                                            |
| course_id     | UUID         | FOREIGN KEY REFERENCES Course(id), NOT NULL | ID of the course the lesson belongs to.                                       |
| title         | VARCHAR(100) | NOT NULL                  | Title of the lesson.                                                        |
| content       | TEXT         | NOT NULL                  | Content of the lesson.                                                      |
| created_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the lesson was created.                                        |
| updated_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the lesson was last updated.                                   |

### SpacedRepetitionItem
| Field         | Type         | Constraints               | Description                                                                 |
|---------------|--------------|---------------------------|-----------------------------------------------------------------------------|
| id            | UUID         | PRIMARY KEY, NOT NULL     | Unique identifier for each item.                                              |
| lesson_id     | UUID         | FOREIGN KEY REFERENCES Lesson(id), NOT NULL | ID of the lesson the item belongs to.                                         |
| word          | VARCHAR(50)  | NOT NULL                  | Word or phrase to learn.                                                    |
| definition    | TEXT         | NOT NULL                  | Definition of the word or phrase.                                             |
| next_review   | TIMESTAMP    | NOT NULL                  | Next scheduled review date.                                                 |
| created_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the item was created.                                        |
| updated_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the item was last updated.                                   |

### LeaderboardEntry
| Field         | Type         | Constraints               | Description                                                                 |
|---------------|--------------|---------------------------|-----------------------------------------------------------------------------|
| id            | UUID         | PRIMARY KEY, NOT NULL     | Unique identifier for each entry.                                             |
| user_id       | UUID         | FOREIGN KEY REFERENCES User(id), NOT NULL | ID of the user.                                                             |
| score         | INTEGER      | NOT NULL                  | Score achieved by the user.                                                   |
| rank          | INTEGER      | NOT NULL                  | Rank of the user on the leaderboard.                                          |
| created_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the entry was created.                                         |
| updated_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the entry was last updated.                                    |

### ChatMessage
| Field         | Type         | Constraints               | Description                                                                 |
|---------------|--------------|---------------------------|-----------------------------------------------------------------------------|
| id            | UUID         | PRIMARY KEY, NOT NULL     | Unique identifier for each message.                                           |
| sender_id     | UUID         | FOREIGN KEY REFERENCES User(id), NOT NULL | ID of the sender.                                                           |
| receiver_id   | UUID         | FOREIGN KEY REFERENCES User(id), NOT NULL | ID of the receiver.                                                         |
| content       | TEXT         | NOT NULL                  | Content of the message.                                                       |
| timestamp     | TIMESTAMP    | NOT NULL                  | Timestamp when the message was sent.                                          |
| read          | BOOLEAN      | DEFAULT FALSE             | Indicates whether the message has been read.                                  |

### Language
| Field         | Type         | Constraints               | Description                                                                 |
|---------------|--------------|---------------------------|-----------------------------------------------------------------------------|
| id            | UUID         | PRIMARY KEY, NOT NULL     | Unique identifier for each language.                                          |
| name          | VARCHAR(50)  | UNIQUE, NOT NULL          | Name of the language.                                                       |
| iso_code      | VARCHAR(10)  | UNIQUE, NOT NULL          | ISO code of the language.                                                     |
| created_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the language was created.                                      |
| updated_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the language was last updated.                                 |

### Instructor
| Field         | Type         | Constraints               | Description                                                                 |
|---------------|--------------|---------------------------|-----------------------------------------------------------------------------|
| id            | UUID         | PRIMARY KEY, NOT NULL     | Unique identifier for each instructor.                                        |
| user_id       | UUID         | FOREIGN KEY REFERENCES User(id), NOT NULL | ID of the user who is also an instructor.                                     |
| bio           | TEXT         | NOT NULL                  | Bio of the instructor.                                                        |
| created_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the instructor was created.                                    |
| updated_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the instructor was last updated.                               |

### Payment
| Field         | Type         | Constraints               | Description                                                                 |
|---------------|--------------|---------------------------|-----------------------------------------------------------------------------|
| id            | UUID         | PRIMARY KEY, NOT NULL     | Unique identifier for each payment.                                           |
| user_id       | UUID         | FOREIGN KEY REFERENCES User(id), NOT NULL | ID of the user who made the payment.                                          |
| amount        | DECIMAL(10,2)| NOT NULL                  | Amount paid.                                                                  |
| currency      | VARCHAR(3)   | NOT NULL                  | Currency of the payment.                                                      |
| status        | ENUM('pending', 'completed', 'failed') | NOT NULL | Status of the payment.                                                        |
| created_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the payment was created.                                       |
| updated_at    | TIMESTAMP    | NOT NULL                  | Timestamp when the payment was last updated.                                  |

## Relationships

- **1:N Relationship**: User -> Course (One user can create many courses).
- **1:N Relationship**: User -> Lesson (One user can create many lessons).
- **1:N Relationship**: User -> SpacedRepetitionItem (One user can have many items).
- **1:N Relationship**: User -> LeaderboardEntry (One user can have many entries).
- **1:N Relationship**: User -> ChatMessage (One user can send/receive many messages).
- **1:N Relationship**: User -> Payment (One user can make many payments).
- **N:N Relationship**: User <-> Course (Many users can enroll in many courses).
- **1:N Relationship**: Course -> Lesson (One course can have many lessons).
- **1:N Relationship**: Lesson -> SpacedRepetitionItem (One lesson can have many items).
- **1:N Relationship**: Course -> Payment (One course can generate many payments).

## Primary & Foreign Keys

- **Primary Keys**:
  - `id` in `User`
  - `id` in `Course`
  - `id` in `Lesson`
  - `id` in `SpacedRepetitionItem`
  - `id` in `LeaderboardEntry`
  - `id` in `ChatMessage`
  - `id` in `Payment`
  - `id` in `Language`
  - `id` in `Instructor`

- **Foreign Keys**:
  - `user_id` in `User`
  - `course_id` in `Course`
  - `lesson_id` in `Lesson`
  - `language_id` in `Course`
  - `instructor_id` in `Course`
  - `sender_id` in `ChatMessage`
  - `receiver_id` in `ChatMessage`
  - `user_id` in `Payment`

## Index Strategy

- **Index on `User.username`**: B-tree, unique, supports login and registration queries.
- **Index on `Course.title`**: B-tree, supports search and filtering.
- **Index on `Lesson.created_at`**: B-tree, supports sorting and pagination.
- **Index on `SpacedRepetitionItem.next_review`**: B-tree, supports scheduling and reminders.
- **Index on `LeaderboardEntry.score`**: B-tree, supports ranking and sorting.
- **Index on `ChatMessage.timestamp`**: B-tree, supports chronological messaging.
- **Index on `Payment.amount`**: B-tree, supports financial reporting and analysis.

## Partitioning & Sharding

- **Partitioning Strategy**: Not required for MVP. Expected scale will not necessitate partitioning.
- **Sharding Strategy**: Not required for MVP. Expected scale will not necessitate sharding.

## Audit & Soft Delete Patterns

- **Audit Logs**: 
  - `created_at`: Automatically populated on creation.
  - `updated_at`: Automatically populated on update.
- **Soft Deletes**: 
  - `deleted_at`: Nullable timestamp indicating deletion. Set to `NULL` for active records.

By following this data model, LanguageMaster will be well-equipped to handle the initial 100k users and scale effectively as the platform grows.