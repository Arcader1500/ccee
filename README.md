# CCEE Quiz Platform

A comprehensive, local quiz application designed to help students master the CCEE syllabus. This repository contains the full stack: the Next.js frontend application, raw syllabus data, and Python scripts for data processing and refinement.

## 🚀 Features

-   **Subject Dashboard**: visual progress tracking for all courses.
-   **Interactive Quizzes**: Chapter-wise quizzes with immediate feedback, timers, and explanations.
-   **Premium UI**: "Cosmic Glass" aesthetic built with Tailwind CSS and Framer Motion.
-   **Smart Content**: Questions are refined and randomized to ensure balanced difficulty.
-   **Local & Cloud**: Uses Supabase for backend services while maintaining local progress tracking.

## 📂 Repository Structure

```
├── quiz-app/               # Main Next.js Frontend Application
│   ├── app/                # App Router pages and layouts
│   ├── components/         # Reusable UI components
│   ├── public/data/        # JSON files containing quiz questions
│   └── ...
├── Syllabus/               # Raw Syllabus Data
│   ├── *.pdf               # Original PDF syllabus files
│   ├── raw_texts/          # Extracted text files
│   └── extract_pdf.py      # Script to extract text from PDFs
├── RefinedSyllabus/        # Processed Syllabus (Markdown)
├── refine_questions.py     # Script to randomize and balance questions
├── refine_remaining_chapters.py # Additional refinement script
└── README.md               # Project Documentation
```

## 🛠️ Tech Stack

-   **Frontend**: [Next.js 14](https://nextjs.org/), [React 19](https://react.dev/)
-   **Styling**: [Tailwind CSS 4](https://tailwindcss.com/), [Framer Motion](https://www.framer.com/motion/)
-   **Backend/Database**: [Supabase](https://supabase.com/)
-   **Data Processing**: Python (pypdf, json)

---

## 🏃‍♂️ Getting Started

### Prerequisites

-   **Node.js**: v18 or higher
-   **Python**: v3.8 or higher
-   **npm** or **yarn**

### 1. Frontend Setup (`quiz-app`)

The frontend is located in the `quiz-app` directory.

1.  **Navigate to the directory**:
    ```bash
    cd quiz-app
    ```

2.  **Install Dependencies**:
    ```bash
    npm install
    ```

3.  **Environment Configuration**:
    -   Copy `SUPABASE_ENV_TEMPLATE.txt` to a new file named `.env.local`.
    -   Fill in your Supabase credentials:
        ```env
        NEXT_PUBLIC_SUPABASE_URL=your-project-url
        NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key
        ```

4.  **Database Setup**:
    -   Run the SQL commands from `supabase_setup.sql` in your Supabase SQL Editor to create the necessary tables.

5.  **Run Development Server**:
    ```bash
    npm run dev
    ```
    Open [http://localhost:3000](http://localhost:3000) in your browser.

### 2. Data Processing Pipeline

This repository includes scripts to manage the quiz content.

#### Syllabus Extraction
To extract text from new syllabus PDFs:

1.  Place PDF files in the `Syllabus/` folder.
2.  Install `pypdf`:
    ```bash
    pip install pypdf
    ```
3.  Run the extraction script:
    ```bash
    python Syllabus/extract_pdf.py
    ```
    Extracted text will be saved in `Syllabus/raw_texts/`.

#### Question Refinement
To randomize options and balance correct answers in the quiz JSON files:

1.  Ensure your JSON files are in `quiz-app/public/data/[subject]/[chapter]/questions.json`.
2.  Run the refinement script:
    ```bash
    python refine_questions.py
    # or
    python refine_remaining_chapters.py
    ```
    This will shuffle options and ensure correct answer positions are randomized.

---

## 📝 Managing Content

### Adding New Quizzes
Quiz data is stored in JSON files within `quiz-app/public/data/`.

**Directory Structure**:
`quiz-app/public/data/[subject_id]/[chapter_id]/questions.json`

**JSON Format**:
```json
[
  {
    "id": "unique_id",
    "text": "Question text?",
    "options": [
      { "id": "a", "text": "Option 1" },
      { "id": "b", "text": "Option 2" },
      { "id": "c", "text": "Option 3" },
      { "id": "d", "text": "Option 4" }
    ],
    "correctOptionId": "b",
    "hint": "Optional hint for the user.",
    "explanation": "Explanation displayed after answering."
  }
]
```

## 🤝 Contributing

1.  Fork the repository.
2.  Create a feature branch (`git checkout -b feature/NewFeature`).
3.  Commit your changes.
4.  Push to the branch.
5.  Open a Pull Request.
