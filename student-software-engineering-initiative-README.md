# Student Software Engineering Project Initiative

## Overview

This initiative consists of two interconnected software projects designed to give Computer Science and Software Engineering students practical experience in building, maintaining, and contributing to real-world software.

The projects are intended to accommodate students at different skill levels—from beginners who are learning programming fundamentals to more experienced students who want to work on backend systems, APIs, databases, compilers, infrastructure, UI/UX, testing, and software architecture.

The initiative will be developed progressively alongside the Computer Science curriculum. Since students are introduced to **Python and Java as early as Year 1, Semester 1**, these projects provide an opportunity to immediately apply those skills to software that can actually be used by students.

The two projects are:

1. **Past Papers, Tests & Notes Platform**
2. **Past Papers & Tests Solver**

The first project serves as the academic content repository and exposes an API that the second project can consume.

---

# Project 1: Past Papers, Tests & Notes Platform

## Purpose

A web-based academic resource platform where students can upload, discover, organize, search, and download past papers, tests, examinations, lecture notes, and other academic resources.

The platform will also provide a structured database of academic questions that can eventually be consumed by the second project through an API.

## Technology

- **Language:** Python
- **Framework:** Django
- **Backend:** Django
- **Frontend:** Django templates / Django frontend
- **Database:** Relational database supported by Django
- **API:** Django REST API for integration with other applications

## Core Features

### 1. Resource Upload

Users can upload academic resources such as:

- Past examination papers
- Tests
- Assignments
- Lecture notes
- Revision materials
- Other approved academic documents

Resources should contain structured metadata, including:

- Course/unit
- Course code
- Academic year
- Semester
- Resource type
- Test or examination
- Lecturer/uploader
- Description

### 2. User Profiles

The platform will have user accounts and profiles.

Special consideration will be given to **verified students and lecturers**.

Profiles may display:

- Name
- Role
- Institution
- Courses/units associated with the user
- Resources uploaded
- Verification status

Uploader verification helps establish trust in the resources available on the platform.

### 3. Site-Wide Search

Users should be able to search across the entire platform.

Search can include:

- Course code
- Course name
- Year
- Semester
- Test/examination
- Lecturer
- Keywords
- Document title

### 4. Organization and Categorization

Resources should be organized into a predictable hierarchy.

Example:

**Course → Year → Semester → Resource Type**

A course could contain:

- 2024
  - Test 1
  - Test 2
  - Final Examination
  - Notes
- 2025
  - Test 1
  - Final Examination
  - Notes
- 2026
  - Test 1
  - Final Examination
  - Notes

### 5. Sorting and Filtering

Users should be able to sort and filter resources by:

- Course code
- Course name
- Academic year
- Semester
- Test
- Examination
- Notes
- Uploader

### 6. Download

Users can download available resources.

Download activity could eventually be tracked to provide useful statistics such as:

- Most downloaded courses
- Most useful resources
- Most active contributors

### 7. API

The platform will expose an API for external applications.

The API becomes the bridge between Project 1 and Project 2.

The API could provide:

- Courses
- Questions
- Tests
- Examinations
- Questions by course
- Questions by year
- Question metadata
- Solutions where available
- User/contributor information where appropriate

This makes the platform more than just a website—it becomes an **academic content service** that other student projects can build upon.

---

# Project 2: Past Papers & Tests Solver

## Purpose

A separate application designed to help students practice and solve questions from past papers and tests.

The application consumes questions and other academic information from Project 1 through its API.

The project will particularly focus on programming-related questions and provide an environment where students can write, compile, and test their solutions.

## Technology

- **Primary Language:** Java
- **Backend:** Spring Boot
- **Frontend:** To be determined
- **Compiler/Execution Environment:** Isolated online code execution environment
- **API:** Consumes the API provided by Project 1

## Core Features

### 1. Question Retrieval

The application retrieves questions from the Past Papers & Tests Platform.

Students should be able to select questions based on:

- Course
- Course code
- Year
- Test
- Examination
- Topic
- Difficulty

Example:

```text
CSC 1103
    ↓
2026
    ↓
Test 1
    ↓
Question 4
```

### 2. Interactive Question Solving

Students can open a question and solve it directly within the application.

For programming questions, the application provides a code editor where the student writes their solution.

Example:

```java
public class Main {
    public static void main(String[] args) {

        // Student writes their solution here

    }
}
```

### 3. Online Compilation and Execution

The application compiles and executes the student's code online.

The goal is to make the environment behave as closely as possible to the environment students encounter when writing programming examinations.

The system should provide:

- Compilation
- Execution
- Input
- Output
- Compilation errors
- Runtime errors
- Execution results

### 4. Automatic Testing

Where appropriate, programming questions can have predefined test cases.

The student's solution can be evaluated against these test cases.

Example:

```text
Input:
5

Expected output:
120

Student output:
120

Result:
PASS
```

Multiple test cases can be used to determine whether a solution handles different inputs correctly.

### 5. Practice and Progress

The application can eventually track a student's activity.

Possible features include:

- Questions attempted
- Questions completed
- Questions failed
- Compilation errors
- Successful solutions
- Topics practiced
- Performance over time

This turns the system from a simple question viewer into a **programming practice platform**.

---

# Relationship Between the Two Projects

The two applications should remain **distinct projects**, but they are designed to work together.

### Project 1

**Past Papers, Tests & Notes Platform**

Acts as the:

> Academic content repository and API provider.

### Project 2

**Past Papers & Tests Solver**

Acts as the:

> Interactive learning and problem-solving application.

```text
             PROJECT 1
┌─────────────────────────────────┐
│ Past Papers, Tests & Notes      │
│ Platform                        │
│                                 │
│ Django + Python                 │
│                                 │
│ • Courses                       │
│ • Past papers                   │
│ • Tests                         │
│ • Examinations                  │
│ • Notes                         │
│ • Questions                     │
│ • Users                         │
│ • Uploads                       │
│ • Search                        │
│                                 │
│          REST API               │
└───────────────┬─────────────────┘
                │
                │ API
                ↓
┌─────────────────────────────────┐
│ PROJECT 2                       │
│                                 │
│ Past Papers & Tests Solver      │
│                                 │
│ Java + Spring Boot              │
│                                 │
│ • Retrieve questions            │
│ • Solve questions               │
│ • Code editor                   │
│ • Compile code                  │
│ • Execute code                  │
│ • Run test cases                │
│ • Evaluate solutions            │
│ • Track progress                │
└─────────────────────────────────┘
```

---

# Development Philosophy

The projects are intentionally designed to grow with the students developing them.

A beginner should be able to contribute something meaningful without needing to understand the entire system.

Beginners can work on:

- Django models
- Basic CRUD functionality
- HTML/CSS
- Forms
- Simple API endpoints
- Java classes
- Unit tests
- Documentation

As students become more experienced, they can take on increasingly complex areas such as:

- REST API architecture
- Authentication and authorization
- Database optimization
- Search systems
- File storage
- Spring Boot services
- Code execution infrastructure
- Sandboxing
- Automated testing
- CI/CD
- Cloud deployment
- Security
- System architecture
- Monitoring and observability

This creates a natural progression from **learning programming → contributing to a project → working in a software engineering team → designing production-quality systems**.

---

# Why These Projects?

The objective is not simply to create two applications.

The larger objective is to create an environment where Computer Science and Software Engineering students can gain practical experience by working together on software that has a real purpose.

Students can learn:

- Version control
- Git and GitHub workflows
- Collaborative development
- Code reviews
- Issue tracking
- Agile development
- Testing
- Documentation
- API development
- Database design
- Backend development
- Frontend development
- Deployment
- Software architecture
- Security
- Team communication

The projects therefore become a practical complement to the university curriculum.

Instead of learning Python, Java, databases, networking, software engineering, and other subjects in isolation, students can progressively apply those concepts to a common software ecosystem.

---

# Long-Term Vision

The two initial projects can eventually become the foundation for a larger collection of student-built software.

```text
                    Student Software Ecosystem
                              │
             ┌────────────────┼────────────────┐
             │                │                │
             ↓                ↓                ↓
       Academic        Question/Solver    Other Student
       Repository        Platform           Projects
             │                │
             └─────── API ───┘
                      │
                      ↓
              Shared Academic
                   Data
```

The system can evolve as students progress through the course.

New students can join existing projects, learn from the students who came before them, and eventually become contributors, maintainers, or project leads.

The result is intended to be a **long-running student software engineering initiative**, rather than a one-semester assignment.

---

# Initial Development Roadmap

## Phase 1 — Foundations

Build the minimum viable version of Project 1:

- Django project
- User accounts
- Courses
- Resource uploads
- Resource downloads
- Basic categorization
- Basic search
- Basic frontend

## Phase 2 — API

Introduce the API layer:

- Course endpoints
- Resource endpoints
- Question endpoints
- Filtering
- Authentication
- API documentation

## Phase 3 — Solver

Begin Project 2:

- Spring Boot backend
- API integration
- Question retrieval
- Question interface
- Java code editor
- Compilation
- Execution

## Phase 4 — Automated Evaluation

Add:

- Test cases
- Automatic evaluation
- Results
- Error reporting
- Submission history

## Phase 5 — Student Platform

Expand both systems with:

- Student profiles
- Progress tracking
- Statistics
- Contributions
- Verification
- Better search
- Recommendations
- Discussion/feedback features

## Phase 6 — Production Engineering

Introduce more advanced engineering practices:

- Automated testing
- CI/CD
- Containerization
- Deployment
- Monitoring
- Security hardening
- Performance optimization
- Documentation
- Code review processes

---

# Core Principle

**Build software while learning software engineering.**

The projects should not require students to already be experts. Instead, they should provide a place where students can start with what they know, contribute at their current level, learn from other contributors, and progressively take on more difficult engineering problems.

The first project establishes the **academic data and content infrastructure**.

The second project uses that infrastructure to create an **interactive learning and programming practice environment**.

Together, they provide a practical foundation for students to learn not only how to write code, but how to **build and maintain real software as a team**.
