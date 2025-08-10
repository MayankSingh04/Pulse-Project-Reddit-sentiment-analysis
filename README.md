# Pulse: A Real-Time Social Sentiment & Anomaly Detection Engine

![Build Status](https://img.shields.io/badge/build-passing-brightgreen)
![Tech Stack](https://img.shields.io/badge/tech-Docker%2C%20Kubernetes%2C%20Python%2C%20React-blue)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A cloud-native, event-driven application that ingests a live stream of social media data, performs real-time AI sentiment analysis, and visualizes the results on a live dashboard.

---

## 🚀 Live Demo

This is a live recording of the final application dashboard, showing real-time comments from Reddit being analyzed and displayed.

_(**Action Required:** You need to record a GIF of your dashboard and replace this line. Use a tool like Giphy Capture or Kap on your Mac.)_

---

## 🎯 The Problem

In today's fast-paced digital world, public opinion can shift in minutes. Businesses, researchers, and journalists need to understand the public's sentiment on various topics, but the sheer volume and noise of social media make this incredibly difficult. "Pulse" solves this by providing an automated engine to tap into these conversations, understand the emotion behind them, and detect significant trends as they happen.

---

## ✨ Key Features

- **Real-Time Data Ingestion:** Connects to the Reddit API to stream live comments from any subreddit.
- **AI-Powered Sentiment Analysis:** Each comment is processed by a pre-trained NLP model to determine if it's POSITIVE or NEGATIVE and assign a confidence score.
- **Live-Updating Dashboard:** A modern frontend built with React that displays sentiment results as they are processed, without needing to refresh the page.
- **Microservices Architecture:** The application is built with independent, containerized services for ingestion, analysis, and presentation.
- **Event-Driven Communication:** Services communicate asynchronously and reliably using a Redpanda (Kafka-compatible) data stream.

---

## 🏗️ Architecture

The application is built using a modern, event-driven microservices architecture. Each service is a containerized application with a single responsibility.

_(**Action Required:** Use a tool like [draw.io](https://app.diagrams.net/) to create a simple diagram showing the flow and replace this line.)_

**Data Flow:**

1.  The **Data Ingestor** fetches live comments from the Reddit API.
2.  It publishes each comment as a message to the `user-data` topic in **Redpanda**.
3.  The **AI Analyzer** consumes messages from this topic, performs sentiment analysis, and publishes the enriched data to the `sentiment-results` topic.
4.  The **Dashboard Backend** consumes from `sentiment-results` and pushes the data to connected clients via WebSockets.
5.  The **Dashboard Frontend** receives the data and displays it live.

---

## 🛠️ Tech Stack

| Category        | Technology                                        |
| :-------------- | :------------------------------------------------ |
| **Frontend**    | React, Vite, WebSockets                           |
| **Backend**     | Python, FastAPI, Node.js                          |
| **AI/ML**       | Hugging Face Transformers, PyTorch                |
| **Data Stream** | Redpanda (Kafka-compatible)                       |
| **DevOps**      | Docker, Docker Compose, GitHub Actions, Terraform |
| **Cloud**       | AWS (EC2, EKS, S3, Lambda)                        |

---

## 🏃 How to Run Locally

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/pulse-project.git](https://github.com/your-username/pulse-project.git)
    cd pulse-project
    ```
2.  **Create a `.env` file** in the root directory and add your Reddit API credentials:
    ```
    REDDIT_CLIENT_ID=...
    REDDIT_CLIENT_SECRET=...
    REDDIT_USER_AGENT=...
    REDDIT_USERNAME=...
    REDDIT_PASSWORD=...
    ```
3.  **Run the application using Docker Compose:**
    ```bash
    docker-compose up --build
    ```
4.  **View the dashboard** by navigating to `http://localhost:3000` in your browser.

---

## 🎓 What I Learned

This project was a deep dive into building a full-stack, cloud-native application. Key skills developed include:

- Designing and implementing a distributed, microservices-based system.
- Managing real-time data flow with a streaming platform (Redpanda/Kafka).
- Integrating and serving a machine learning model as a containerized service.
- Containerizing a multi-service application with Docker and Docker Compose.
- Building a complete CI/CD pipeline with GitHub Actions for automated builds and deployments.
