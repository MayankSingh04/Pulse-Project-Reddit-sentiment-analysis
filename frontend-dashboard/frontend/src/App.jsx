import { useState, useEffect } from "react";
import { Line } from "react-chartjs-2";
import { Chart, registerables } from "chart.js";
import "./App.css";

Chart.register(...registerables);

function App() {
  const [messages, setMessages] = useState([]);
  const [stats, setStats] = useState({ pos: 0, neg: 0 });
  const [chartData, setChartData] = useState({ labels: [], datasets: [] });

  useEffect(() => {
    const ws = new WebSocket("ws://localhost:8000/ws");

    ws.onmessage = (event) => {
      const newMessage = JSON.parse(event.data);

      setMessages((prev) => [newMessage, ...prev.slice(0, 19)]); // Keep max 20 messages

      setStats((prev) => ({
        pos:
          prev.pos +
          (newMessage.sentiment_analysis.label === "POSITIVE" ? 1 : 0),
        neg:
          prev.neg +
          (newMessage.sentiment_analysis.label === "NEGATIVE" ? 1 : 0),
      }));
    };

    return () => ws.close();
  }, []);

  useEffect(() => {
    setChartData({
      labels: messages.map(() => "").reverse(), // Create empty labels
      datasets: [
        {
          label: "Sentiment Score",
          data: messages.map((msg) => msg.sentiment_analysis.score).reverse(),
          fill: true,
          backgroundColor: "rgba(99, 108, 255, 0.2)",
          borderColor: "rgba(99, 108, 255, 1)",
          tension: 0.3,
        },
      ],
    });
  }, [messages]);

  const chartOptions = {
    maintainAspectRatio: false,
    scales: { y: { min: 0, max: 1 } },
    plugins: { legend: { display: false } },
  };

  return (
    <div className="App">
      <header>
        <h1>Pulse: Live Reddit Sentiment</h1>
        <h2>Tracking r/worldnews</h2>
      </header>

      <div className="stats-container">
        <h3>Live Sentiment Trend</h3>
        <Line data={chartData} options={chartOptions} />
      </div>

      <div className="feed">
        {messages.map((msg, index) => (
          <div key={index} className="message-card">
            <p className="source-text">{msg.source_text}</p>
            <div className="card-footer">
              <div
                className="sentiment"
                style={{
                  color:
                    msg.sentiment_analysis.label === "POSITIVE"
                      ? "#2ecc71"
                      : "#e74c3c",
                }}
              >
                {msg.sentiment_analysis.label} (
                {msg.sentiment_analysis.score.toFixed(2)})
              </div>
              <a href={msg.link} target="_blank" rel="noopener noreferrer">
                by {msg.author}
              </a>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;
