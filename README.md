0-degree Mailer 📧
==================

**Generate personalized, project-aware cold emails for job applications in seconds.**

* * * * *

0-degree Mailer is an intelligent application designed to eliminate the friction of writing compelling cold emails to recruiters. By simply providing a job posting URL, it analyzes the required skills, matches them against your personal project portfolio, and leverages the speed of Groq and Llama 3 to draft a perfectly tailored email with your most relevant work.

✨ Features
----------

-   **🔗 URL-Based Job Analysis**: Pastes any job posting URL to automatically scrape and understand its content.

-   **🧠 Smart Project Matching**: Uses **ChromaDB** to create a vector index of your projects. It intelligently finds and showcases your most relevant projects for the specific job role.

-   **✍️ Customizable Tone & Purpose**: Tailor the email's voice (Formal, Professional, Friendly) and objective (Internship, Full-time, Freelance) with simple dropdowns.

-   **⚡ Blazing-Fast Generation**: Powered by the **Groq API** and Llama 3, generating sophisticated emails in near real-time.

-   **🖥️ Interactive UI**: A clean and seamless frontend built with **Streamlit**, complete with a "Copy to Clipboard" feature for convenience.

* * * * *

🛠️ Tech Stack
--------------

-   **Frontend**: **Streamlit**

-   **LLM Orchestration**: **LangChain**

-   **LLM Provider**: **Groq** (using Llama 3 70B)

-   **Vector Database**: **ChromaDB**

-   **Programming Language**: **Python**

* * * * *

🧠 How It Works
---------------

The application follows a streamlined process to generate the perfect cold email:

1.  **Input**: The user provides a job URL, a desired tone, and the purpose of the email.

2.  **Scraping & Extraction**: The application scrapes the job description from the URL. The Llama 3 model, via LangChain, extracts key skills required for the role.

3.  **Project Retrieval**: These extracted skills are converted into embeddings and used to query the ChromaDB vector store, which contains the user's pre-indexed project portfolio.

4.  **Contextual Augmentation**: The top matching projects (those most relevant to the job's skills) are retrieved.

5.  **Email Generation**: The job description, relevant projects, tone, and purpose are fed into a final prompt. The LLM then generates a polished, context-aware cold email.

6.  **Display**: The final email is presented to the user in the Streamlit interface, ready to be copied and sent.

* * * * *

🚀 Getting Started
------------------

Follow these steps to set up and run the project locally.

### Prerequisites

-   Python 3.10 or higher

-   Pip package manager

### 1\. Clone the Repository

Bash

```
git clone https://github.com/yadavankush2404/0-degree-mailer.git
cd 0-degree-mailer

```

### 2\. Install Dependencies

Install all the required Python packages.

Bash

```
pip install -r requirements.txt

```

### 3\. Set Up Environment Variables

Create a `.env` file in the root directory of the project and add your Groq API key:

Code snippet

```
GROQ_API_KEY="your-groq-api-key-here"

```

### 4\. Populate Your Project Portfolio

Before running the app, you need to load your personal projects into the ChromaDB vector store.

1.  In the resourse directory, ingest your data into  `my_portfolio.csv` file


### 5\. Run the Streamlit App

You're all set! Launch the application using the following command:

Bash

```
streamlit run main.py

```

The application should now be open and running in your web browser.

* * * * *

🤝 Contributing
---------------

Contributions are welcome! If you have ideas for new features or improvements, feel free to fork the repository, make your changes, and submit a pull request.

1.  Fork the Project

2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)

3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)

4.  Push to the Branch (`git push origin feature/AmazingFeature`)

5.  Open a Pull Request

* * * * *
