# AuraDocs 

AuraDocs is an intelligent, context-aware document management engine written in Python. Moving past archaic, surface-level sorting systems that blindly categorize files by extension names, AuraDocs opens your PDF files, parses the structural text data from the first page, and leverages the Google Gemini API (`gemini-2.5-flash`) to contextually analyze and sort documents into custom, subject-specific directories.

## Features
-Semantic Classification**: Analyzes document content over file metadata using advanced language models.
-Dynamic File Shuffling**: Automatically handles file path translations and directories (e.g., `Math`, `Computer Science`, `Finance`) on the fly.
- **Resilient Exception Architecture**: Fully wrapped in defensive try-except blocks to gracefully manage network hiccups or unreadable files without script termination.

##System Architecture



1.Extraction: `pypdf` targets the baseline document array and strips text content.
2. Analysis: Text payloads are packed into structured instructions and pushed to the Gemini API.
3. Execution: The local filesystem handles target structural checks and relocates files using `os` pathways.

