🚀 LLM Router API

📌 Overview
This project implements an LLM Router that receives a user query, analyzes its complexity, and routes it to the appropriate language model.
The system is built using FastAPI and OpenAI models, ensuring efficient and scalable query handling.

🎯 Features
🔍 Query complexity classification (Simple / Medium / Complex)
🤖 Dynamic model routing
⚡ FastAPI-based REST API
🛡️ Error handling with fallback response
📊 Clean and structured JSON output

🧠 Models Used
| Complexity | Model       |
| ---------- | ----------- |
| Simple     | gpt-4o-mini |
| Medium     | gpt-4.1     |
| Complex    | gpt-4.1     |

⚙️ Routing Logic
The system uses a hybrid approach:
1. Keyword-Based Classification
* "what is", "define" → Simple
* "explain", "how", "why" → Medium

2. Length-Based Fallback
* < 8 words → Simple
* 8–20 words → Medium
* > 20 words → Complex
This approach ensures:
* Low latency ⚡
* Cost efficiency 💰
* Good accuracy 🎯

🏗️ Project Structure
llm-router/
│
├── app/
│   ├── main.py        # FastAPI entry point
│   ├── router.py      # Complexity classification logic
│   ├── models.py      # LLM interaction
│
├── .env               # API key (not included in repo)
├── requirements.txt
├── .gitignore
└── README.md

🔧 Installation & Setup
1. Clone Repository
git clone https://github.com/your-username/llm-router.git
cd llm-router
2. Create Virtual Environment (Recommended)
python -m venv venv
venv\Scripts\activate
3. Install Dependencies
pip install -r requirements.txt

▶️ Running the Application
python -m uvicorn app.main:app --reload

🌐 API Documentation
Open in browser:
http://127.0.0.1:8000/docs

📡 API Endpoint
POST `/ask`
Request:
json
{
  "question": "Explain Kubernetes pods"
}

Response:
json
{
  "complexity": "medium",
  "model_used": "gpt-4.1",
  "answer": "A Kubernetes Pod is the smallest deployable unit..."
}

⚠️ Error Handling
If API quota is exceeded or fails, the system returns a fallback mock response to ensure reliability.

🧪 Example Output (With Fallback)
json
{
  "complexity": "simple",
  "model_used": "gpt-4o-mini",
  "answer": "(Mock Response) AI stands for Artificial Intelligence...",
  "status": "fallback_used"
}

🧠 Design Decisions
✅ Used rule-based classification for speed and simplicity
✅ Avoided extra API calls for classification (cost-efficient)
✅ Added fallback handling for robustness
✅ Modular code design for scalability

🚀 Future Improvements
🔹 AI-based complexity classification
🔹 Logging and monitoring
🔹 Deployment on cloud (AWS / Render)
🔹 Frontend UI integration

⭐ Conclusion
This project demonstrates:
* API design using FastAPI
* Intelligent routing of LLM queries
* Efficient system design with cost and performance considerations
