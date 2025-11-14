🌤️ SkyDeploy Companion

A conversational assistant that creates and manages AWS resources using simple natural language commands.

🚀 Overview

SkyDeploy Companion is a lightweight conversational DevOps assistant that lets users interact with AWS using plain-language commands. Instead of navigating the AWS console, users can simply type instructions like “create bucket my-site-demo” or “list buckets”, and the system performs the actions automatically.

SkyDeploy Companion is built without heavy AI models.
Instead, it uses a rule-based command interpreter (regex + intent matching) to understand user messages and execute AWS operations through Boto3.

It is built for beginners, hackathons, and students who want to simplify cloud automation.

📖 Project Story
⭐ Inspiration

Many new AWS learners find the cloud console overwhelming for simple tasks like creating a bucket or deploying a small Lambda function. I wanted to build a tool that feels like chatting with a helper—without needing complex cloud knowledge or expensive AI models. This sparked the idea behind SkyDeploy Companion.

💡 What it does

SkyDeploy Companion lets users:

Create S3 buckets through chat

List existing AWS buckets

Configure a bucket for static website hosting

Deploy basic Lambda functions (optional)

View results in a clean chat-style interface

All with natural-language commands such as:

create bucket demo-portfolio-123

list all buckets

prepare bucket demo-portfolio-123 for hosting

🛠️ How we built it

The backend is built using Python, Flask, and Boto3.
A rule-based interpreter processes user messages using regular expressions, identifies the intent, and maps it to AWS actions like:

create_s3_bucket()

list_s3_buckets()

prepare_s3_website()

The frontend is a simple HTML/CSS/JS chat interface that sends messages to the backend through a REST API and displays the response immediately.

This architecture keeps the project:

Lightweight

Affordable

Easy to clone and extend

Beginner-friendly

⚠️ Challenges we ran into

Some major challenges included:

Designing regex patterns that understood flexible user commands

Managing AWS S3 permissions for public website hosting

Handling edge cases like bucket name conflicts

Ensuring predictable behavior without using AI agents

🏆 Accomplishments we’re proud of

Built a working conversational cloud assistant without any AI models

Successfully automated S3 website hosting through chat

Created a clean, extensible project structure for future improvements

Made cloud deployment easier for beginners and students

📚 What we learned

Through this project, we learned:

How to build simple natural-language interpreters

Deep understanding of AWS S3, IAM, and Lambda

How to trigger AWS operations through Python Boto3

How to design chat-style user interfaces

Importance of error handling in cloud tasks

🔮 What’s next for SkyDeploy Companion

Future improvements include:

Support for DynamoDB, CloudWatch, and EC2

Adding a basic dashboard to visualize deployed resources

Optional LLM integration for advanced intent detection

Deploying both backend and frontend for live testing

User authentication for multi-user access

🧰 Built With

Python

Flask

JavaScript

HTML

CSS

AWS S3

AWS Lambda

AWS IAM

Boto3 (AWS Python SDK)

🛠️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/vdjoshii/skydeploy-companion.git
cd skydeploy-companion

2️⃣ Set up a virtual environment (recommended)
python -m venv venv
.\venv\Scripts\activate     # Windows
source venv/bin/activate   # Mac/Linux

3️⃣ Install backend dependencies
pip install -r backend/requirements.txt

4️⃣ Configure AWS CLI
aws configure


Enter your:

AWS Access Key ID

AWS Secret Access Key

AWS Region (e.g., us-east-1)

5️⃣ Run the backend server
python backend/app.py

6️⃣ Run the frontend

Option A: Open frontend/index.html directly
Option B: Serve via Python:

python -m http.server 8000


Open:

http://localhost:8000/frontend/index.html

💬 Example Commands
Create bucket
create bucket my-demo-site

List buckets
list all buckets

Prepare for static hosting
prepare bucket my-demo-site for hosting

🔗 Try It Out
📂 GitHub Repository

https://github.com/vdjoshii/skydeploy-companion.git