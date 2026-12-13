# Marathi Local Guide

A lightweight REST API developed using Python and Flask
that helps users understand commonly used Marathi slang
and local expressions through English translations.

## Project Overview

Marathi Local Guide aims to reduce language barriers
for tourists, students, professionals, and individuals
who are unfamiliar with everyday Marathi expressions
used in Maharashtra.

The application accepts Marathi slang written in English
characters and returns its corresponding English meaning
through a REST API.

## Objectives

- Simplify understanding of Marathi slang.
- Improve communication for non-Marathi speakers.
- Provide quick dictionary-based translations.
- Implement RESTful APIs using Flask.
- Support JSON-based communication.

## Features

- Marathi slang translation
- Case-insensitive lookup
- REST API integration
- JSON request and response
- Dictionary-based data storage
- Fallback response for unknown expressions

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Flask | Backend Framework |
| REST API | Communication |
| JSON | Data Exchange |
| Python Dictionary | Data Storage |
| Postman | API Testing |

## Project Structure

```text
marathi-local-guide/
│
├── app.py
├── requirements.txt
├── product.md
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PallaviGawai31/marathi-local-guide.git
```

### 2. Navigate to the Project

```bash
cd marathi-local-guide
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The application will start at:

```text
http://127.0.0.1:5000
```

Debug mode is intended for local development only.

## API Documentation

### Translate Marathi Slang

| Property | Value |
|----------|-------|
| Endpoint | /translate |
| Method | POST |
| Content-Type | application/json |

### Sample Request

```json
{
    "text": "Jhakaas"
}
```

### Sample Response

```json
{
    "slang": "jhakaas",
    "meaning": "Awesome"
}
```

### Unknown Slang Response

```json
{
    "slang": "unknown",
    "meaning": "Slang not found in local dictionary"
}
```

## Supported Marathi Expressions

| Marathi Slang | English Meaning |
|---------------|-----------------|
| Kay challay | What is going on? |
| Jhakaas | Awesome |
| Bindass | Carefree or cool |
| Scene aahe | There is a problem or situation |
| Aata baghu | Let's see |

## Current Limitations

- Limited predefined vocabulary.
- Requires exact spelling apart from capitalization.
- Does not support contextual sentence translation.
- Uses in-memory dictionary storage.
- No graphical user interface.

## Future Enhancements

- AI-powered contextual translation.
- Natural Language Processing integration.
- Marathi Devanagari script support.
- React-based interactive user interface.
- Database integration using PostgreSQL.
- Voice-to-text translation.
- Regional dialect recognition.
- User-contributed slang dictionary.
- Example sentences and pronunciation support.
- Swagger API documentation.

## Skills Demonstrated

- Python Programming
- REST API Development
- Flask Framework
- JSON Data Handling
- Dictionary Operations
- Backend Development
- String Processing

## Author

**Pallavi Gawai**

B.E. Computer Engineering

Savitribai Phule Pune University

[GitHub Profile](https://github.com/PallaviGawai31)

---

If you find this project useful, consider giving it a star!
