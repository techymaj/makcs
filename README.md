# MAKCS

## A student-led CS ecosystem.

**MAKCS** is a student-led initiative focused on learning Computer Science and Software Engineering by **building real software together**.

The goal is simple:

> **Don't wait until final year to build serious software. Learn software engineering by building it throughout your degree.**

MAKCS is intended to be a place where students can start as beginners, make meaningful contributions, learn from other students, and progressively take on more complex engineering responsibilities.

The progression we want to encourage is:

```text
Beginner
   ↓
Contributor
   ↓
Developer
   ↓
Engineer
   ↓
Maintainer
```

You do not need to already be an expert to participate.

---

# Why MAKCS?

University courses teach important foundations: programming, databases, networking, algorithms, software engineering, mathematics, and more.

But learning these subjects in isolation is different from using them to build and maintain a real system.

MAKCS exists to bridge that gap.

Instead of:

```text
Learn Python
Learn Java
Learn Databases
Learn Git
Learn Software Engineering
        ↓
      Final Year
        ↓
   Build a project
```

we want:

```text
Learn
  ↓
Build
  ↓
Contribute
  ↓
Collaborate
  ↓
Break things
  ↓
Fix them
  ↓
Review code
  ↓
Deploy
  ↓
Maintain
  ↓
Teach the next contributor
```

The projects are therefore not just applications.

They are **learning environments**.

Students learn by working on software that has a real purpose, with other students, using the same practices that professional software teams use.

---

# What Are We Building?

MAKCS will begin with a small ecosystem of connected projects.

```text
                         MAKCS
                           │
          ┌────────────────┼────────────────┐
          │                │                │
          ↓                ↓                ↓
     MakArchive         MakSolve         Future
          │                │             Projects
          │                │
          ↓                │
       MakOCR              │
          │                │
          └─────── API ────┘
                  │
                  ↓
          Structured Academic
               Resources
```

The initial ecosystem consists of:

1. **MakArchive** — Academic resource repository
2. **MakOCR** — Document processing and OCR system
3. **MakSolve** — Interactive question-solving and programming practice platform

These projects are connected, but they can be developed independently.

---

# 1. MakArchive

**MakArchive** is an academic resource platform for discovering, contributing, organizing, and accessing academic material.

The initial focus is on resources such as:

* Past examination papers
* Tests
* Assignments
* Lecture notes
* Revision materials
* Other approved academic resources

The goal is to make academic resources easier to find while creating a structured foundation that other MAKCS applications can use.

## Planned Features

### Resource Uploading

Students and other approved contributors will be able to upload resources.

Resources can contain metadata such as:

* Course/unit
* Course code
* Academic year
* Semester
* Resource type
* Test/examination
* Lecturer
* Description
* Uploader

### User Profiles

Users can have profiles containing:

* Name
* Role
* Institution
* Associated courses
* Uploaded resources
* Verification status

Verification can eventually help establish trust in resources and contributors.

### Search

Resources should be searchable by:

* Course code
* Course name
* Academic year
* Semester
* Resource type
* Lecturer
* Keywords
* Document title

### Organization

Resources should follow a predictable structure:

```text
Course
 └── Year
      └── Semester
           └── Resource Type
```

For example:

```text
CSC 1103
├── 2025
│   ├── Test 1
│   ├── Test 2
│   └── Final Examination
│
└── 2026
    ├── Test 1
    ├── Test 2
    └── Final Examination
```

### Resource Viewer

MakArchive is intended to provide more than a download button.

A resource can eventually be viewed as:

```text
┌──────────────────────────────────────────┐
│ Text | Original | Compare                │
├──────────────────────────────────────────┤
│                                          │
│   Structured representation              │
│                                          │
│   Question 1                             │
│   Question 2                             │
│   Question 3                             │
│                                          │
└──────────────────────────────────────────┘
```

The **Original** representation remains the source document.

The **Text** representation is a normalized, computer-generated representation designed to make academic resources easier to read, search, process, and consume through an API.

A future **Compare** mode can allow students to compare the generated representation with the original document.

---

# 2. MakOCR

**MakOCR** is a planned document-processing and OCR project within the MakArchive ecosystem.

Its purpose is to investigate how we can build our own systems for turning academic documents into structured digital information.

Rather than simply depending on external OCR APIs, MAKCS can use this project as an opportunity for students to learn how OCR and document understanding actually work.

The objective is **not** to immediately build a system that beats commercial OCR systems.

The initial objective is much more practical:

> **Build an OCR and document-understanding system that works reliably on the kinds of academic documents we actually encounter.**

---

## Why MakOCR?

An uploaded document might look like:

```text
PDF / Image
     ↓
Scanned examination
     ↓
Pixels
```

But MakArchive and MakSolve need something much more useful:

```text
Document
   ↓
Text
   ↓
Questions
   ↓
Options
   ↓
Code
   ↓
Tables
   ↓
Equations
   ↓
Structured academic resource
```

MakOCR will investigate the systems required to make that transformation possible.

---

## Planned MakOCR Pipeline

```text
PDF / Image
     ↓
Preprocessing
     ↓
Page Detection
     ↓
Layout Analysis
     ↓
Text Detection
     ↓
Text Recognition
     ↓
Document Structure
     ↓
Structured Resource
```

Possible areas of research and development include:

* Image preprocessing
* Grayscale conversion
* Thresholding
* Noise removal
* Morphological operations
* Deskewing
* Perspective correction
* Connected components
* Text detection
* Character recognition
* Word recognition
* Sequence recognition
* Document layout analysis
* Table extraction
* Code recognition
* Mathematical expression recognition
* Question detection
* Option detection
* Document structure reconstruction

Handwriting recognition may be investigated later.

The initial focus should be **printed academic documents**.

---

## MakOCR Architecture

A possible architecture is:

```text
                    MakArchive
                        │
                        │ uploaded document
                        ↓
                     MakOCR
                        │
              ┌─────────┴─────────┐
              ↓                   ↓
        MakPreprocess          MakLayout
              │                   │
              └─────────┬─────────┘
                        ↓
                  MakRecognition
                        │
                        ↓
                   MakDocument
                        │
                        ↓
              Structured Resource
                   │          │
                   ↓          ↓
              MakArchive   MakSolve
```

The system can be developed incrementally rather than attempting to solve the entire OCR problem at once.

---

# Structured Academic Resources

One of the most important goals of MakArchive and MakOCR is to transform documents into a **standardized representation**.

Instead of giving MakSolve an arbitrary PDF, the API can eventually provide structured data such as:

```json
{
  "resource_id": "abc123",
  "title": "Introduction to Programming — Test 1",
  "course": {
    "code": "CSC 1103",
    "name": "Introduction to Programming"
  },
  "year": 2026,
  "type": "test",
  "questions": [
    {
      "number": 1,
      "type": "multiple_choice",
      "text": "What is the output of the following Java program?",
      "content": [
        {
          "type": "code",
          "language": "java",
          "value": "int x = 10;\nSystem.out.println(x++);"
        }
      ],
      "options": [
        {
          "label": "A",
          "text": "10"
        },
        {
          "label": "B",
          "text": "11"
        },
        {
          "label": "C",
          "text": "9"
        },
        {
          "label": "D",
          "text": "Error"
        }
      ]
    }
  ]
}
```

This creates a common representation that multiple applications can consume.

The important distinction is:

```text
Original document
       ↓
   Source artifact

Generated representation
       ↓
 Normalized structure

API
       ↓
Shared academic data
```

The original document remains the source of truth.

Computer-generated representations must therefore be treated as potentially imperfect and should be verifiable against the original.

---

# 3. MakSolve

**MakSolve** is a planned interactive learning and problem-solving platform built on top of the academic data provided by MakArchive.

Its purpose is to turn static academic resources into things students can actively practise.

MakSolve will initially be particularly useful for programming-related questions.

---

## Planned Features

### Question Retrieval

Students should eventually be able to find questions by:

* Course
* Course code
* Year
* Semester
* Test
* Examination
* Topic
* Difficulty

For example:

```text
CSC 1103
   ↓
2026
   ↓
Test 1
   ↓
Question 4
```

### Interactive Solving

Students can open a question and solve it directly inside the application.

For programming questions:

```java
public class Main {
    public static void main(String[] args) {

        // Student writes their solution here

    }
}
```

### Compilation and Execution

The platform can eventually provide:

* Compilation
* Execution
* Input
* Output
* Compilation errors
* Runtime errors
* Execution results

### Automatic Testing

Programming questions can eventually have predefined test cases.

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

### Progress Tracking

Future versions may track:

* Questions attempted
* Questions completed
* Questions failed
* Topics practised
* Compilation errors
* Successful solutions
* Performance over time

The goal is to turn static past papers into an interactive learning environment.

---

# How the Projects Work Together

The projects are separate, but connected.

```text
                ┌──────────────────────┐
                │      MakArchive      │
                │                      │
                │ Academic resources   │
                │ Search               │
                │ Uploads              │
                │ Viewing              │
                └──────────┬───────────┘
                           │
                           ↓
                ┌──────────────────────┐
                │       MakOCR         │
                │                      │
                │ OCR                  │
                │ Layout analysis      │
                │ Structure extraction │
                │ Document processing  │
                └──────────┬───────────┘
                           │
                           ↓
                ┌──────────────────────┐
                │ Structured Resource  │
                │                      │
                │ Courses              │
                │ Questions            │
                │ Options              │
                │ Code                 │
                │ Tables               │
                │ Equations            │
                └──────────┬───────────┘
                           │
                           │ API
                           ↓
                ┌──────────────────────┐
                │      MakSolve        │
                │                      │
                │ Solve questions      │
                │ Write code           │
                │ Compile              │
                │ Test                 │
                │ Track progress       │
                └──────────────────────┘
```

This gives MAKCS a common technical foundation.

---

# Technology

The projects are intentionally allowed to use different technologies.

## MakArchive

* Python
* Django
* Django REST Framework
* HTML/CSS/JavaScript
* Relational database

## MakOCR

Initially:

* Python
* OpenCV
* NumPy
* Pillow
* SciPy
* Matplotlib

Later:

* PyTorch
* Machine learning models
* Computer vision models
* Sequence recognition
* Document understanding

## MakSolve

* Java
* Spring Boot
* REST API
* Database
* Web-based code editor
* Isolated code execution environment

The exact technology stack can evolve as contributors learn and the projects grow.

---

# Development Philosophy

MAKCS is designed around **learning by building**.

A contributor should not need to understand the entire system before making their first contribution.

A beginner might start with:

* Documentation
* HTML/CSS
* Simple UI changes
* Django models
* CRUD functionality
* Basic Java classes
* Unit tests
* Bug fixes
* Small GitHub issues

As they gain experience, they can move into:

* REST APIs
* Authentication
* Database design
* Search
* File storage
* Backend architecture
* Computer vision
* Machine learning
* OCR
* Document processing
* Spring Boot services
* Code execution
* Testing infrastructure
* CI/CD
* Deployment
* Security
* System architecture
* Monitoring and observability

The important part is that **the project grows with its contributors**.

---

# What You Can Learn

Working on MAKCS can provide practical experience with:

### Software Development

* Python
* Java
* Django
* Spring Boot
* HTML/CSS/JavaScript
* REST APIs
* Databases

### Software Engineering

* Git
* GitHub
* Branching
* Pull requests
* Code reviews
* Issue tracking
* Testing
* Documentation
* CI/CD
* Deployment
* Security
* Software architecture

### Computer Science

* Algorithms
* Data structures
* Databases
* Networking
* Operating systems
* Compilers
* Computer vision
* Machine learning
* Natural language processing
* Information retrieval

### Research

MAKCS can also provide opportunities for students who are interested in research.

For example:

* OCR accuracy
* Document layout analysis
* Mathematical expression recognition
* Academic document datasets
* Computer vision
* Machine learning
* Search and information retrieval
* Educational technology

The projects can therefore become both **engineering projects and research platforms**.

---

# Who Can Contribute?

Everyone interested in building and learning.

You might be:

* A beginner learning your first programming language
* A student comfortable with Python
* A Java developer
* Interested in machine learning
* Interested in computer vision
* Interested in UI/UX
* Interested in databases
* Interested in DevOps
* Interested in testing
* Interested in documentation
* Interested in research
* Interested in software architecture

You do **not** need to know everything.

You need to be willing to learn, contribute, ask questions, and work with other people.

---

# How to Contribute

The intended contribution path is:

```text
Find an issue
     ↓
Understand the problem
     ↓
Create a branch
     ↓
Make your changes
     ↓
Test your changes
     ↓
Open a Pull Request
     ↓
Code review
     ↓
Improve
     ↓
Merge
```

We want contributors to learn the actual workflow used by collaborative software teams.

---

## Good First Contributions

Beginners can start with issues labelled:

```text
good first issue
beginner
documentation
frontend
python
java
```

Other areas will include:

```text
django
spring-boot
machine-learning
computer-vision
ocr
database
testing
devops
ui/ux
research
```

The objective is not to throw a beginner into a complicated codebase.

The objective is to give them a small problem they can understand, solve, and learn from.

---

# Becoming a Maintainer

MAKCS is intended to be long-running.

Students should not simply build a project and abandon it when a semester ends.

Instead:

```text
Student joins
     ↓
Learns
     ↓
Contributes
     ↓
Becomes experienced
     ↓
Reviews other contributions
     ↓
Maintains part of the project
     ↓
Teaches new contributors
```

This creates continuity between generations of students.

A student who joins as a beginner can eventually become one of the people responsible for helping the next group of beginners.

---

# Development Roadmap

The roadmap is intentionally flexible.

## Phase 1 — MAKCS Foundations

* Establish repository structure
* Define contribution workflow
* Create project documentation
* Set up issue tracking
* Establish coding standards
* Establish contribution guidelines

## Phase 2 — MakArchive

Build the first usable version:

* User accounts
* Courses
* Resource uploads
* Resource downloads
* Resource metadata
* Basic search
* Basic filtering
* Resource viewer
* Database structure

## Phase 3 — MakArchive API

Build the API layer:

* Course endpoints
* Resource endpoints
* Question endpoints
* Filtering
* Authentication
* API documentation

## Phase 4 — MakOCR

Begin document processing research:

* Image preprocessing
* Thresholding
* Noise removal
* Deskewing
* Text detection
* Character recognition
* Layout detection
* Question extraction
* Structured document generation

Later:

* Tables
* Code
* Mathematics
* Advanced document understanding

## Phase 5 — MakSolve

Begin the solver platform:

* Spring Boot backend
* API integration
* Question retrieval
* Question interface
* Code editor
* Compilation
* Execution

## Phase 6 — Automated Evaluation

Add:

* Test cases
* Automatic evaluation
* Result reporting
* Submission history
* Error reporting

## Phase 7 — Student Platform

Expand the ecosystem with:

* Student profiles
* Progress tracking
* Statistics
* Contributor profiles
* Verification
* Better search
* Recommendations
* Feedback and discussion

## Phase 8 — Production Engineering

Introduce increasingly advanced engineering practices:

* Automated testing
* CI/CD
* Containerization
* Deployment
* Monitoring
* Security hardening
* Performance optimization
* Code review processes
* Documentation
* Observability

---

# Long-Term Vision

MAKCS should not remain limited to these three projects.

MakArchive, MakOCR, and MakSolve are intended to form the beginning of a larger student software ecosystem.

```text
                         MAKCS
                           │
          ┌────────────────┼─────────────────┐
          │                │                 │
          ↓                ↓                 ↓
     MakArchive         MakSolve       Future Projects
          │
          ↓
       MakOCR
          │
          ↓
   Structured Data
          │
          └──────────────┬───────────────┐
                         ↓               ↓
                    Applications     Research
```

As students identify problems around them, new projects can be added to the ecosystem.

The important thing is that projects should provide opportunities to learn and practise real engineering.

---

# The Core Principle

> **Build software while learning software engineering.**

MAKCS is not about waiting until you are good enough to contribute.

It is about contributing, learning, becoming better, and eventually helping others do the same.

The goal is to create a student engineering culture where:

```text
Students don't just learn about software.

They build it.

They don't just build it.

They maintain it.

They don't just maintain it.

They teach others to build it.
```

---

# Repository Structure

As the ecosystem grows, the repository can evolve toward a structure such as:

```text
makcs/
├── README.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── docs/
│
├── makarchive/
│   ├── backend/
│   ├── frontend/
│   └── ...
│
├── makocr/
│   ├── preprocessing/
│   ├── detection/
│   ├── recognition/
│   ├── document/
│   ├── math/
│   ├── models/
│   ├── datasets/
│   ├── experiments/
│   └── tests/
│
└── maksolve/
    ├── backend/
    ├── frontend/
    └── ...
```

The exact structure is expected to change as the projects mature.

---

# Join the Project

If you are a student interested in building software, learning software engineering, or contributing to any of the projects, you are welcome.

You do not need to already know everything.

You can start with what you know and learn the rest along the way.

**Start by exploring the repository, looking through the issues, and finding an area you want to learn about.**

---

## MAKCS

**A student-led CS ecosystem.**

> **Learn. Build. Contribute. Maintain.**
