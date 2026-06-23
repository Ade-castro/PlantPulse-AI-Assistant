import { useState } from "react";
import {
  Box,
  Button,
  CircularProgress,
  Container,
  Paper,
  TextField,
  Typography,
} from "@mui/material";

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const askQuestion = async () => {
    if (!question.trim()) return;

    const userMessage = { role: "user", text: question };
    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question }),
      });

      const data = await response.json();

      const assistantMessage = {
        role: "assistant",
        text: data.answer,
        sources: data.sources || [],
      };

      setMessages((prev) => [...prev, assistantMessage]);
      setQuestion("");
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: "Error connecting to backend." },
      ]);
    }

    setLoading(false);
  };

  return (
    <Box sx={{ minHeight: "100vh", bgcolor: "#101418", color: "white", py: 4 }}>
      <Container maxWidth="md">
        <Typography variant="h3" align="center" sx={{ mb: 3, fontWeight: 700 }}>
          🌱 PlantPulse AI Assistant
        </Typography>

        <Paper sx={{ p: 3, bgcolor: "#181f25", minHeight: "65vh" }}>
          {messages.length === 0 && (
            <Typography align="center" color="gray">
              Ask me about plant care, watering, sunlight, pests, or health scores.
            </Typography>
          )}

          {messages.map((msg, index) => (
            <Box
              key={index}
              sx={{
                display: "flex",
                justifyContent: msg.role === "user" ? "flex-end" : "flex-start",
                mb: 2,
              }}
            >
              <Box
                sx={{
                  maxWidth: "75%",
                  p: 2,
                  borderRadius: 3,
                  bgcolor: msg.role === "user" ? "#2e7d32" : "#263238",
                }}
              >
                <Typography>{msg.text}</Typography>

                {msg.sources && msg.sources.length > 0 && (
                  <Box sx={{ mt: 2 }}>
                    <Typography variant="subtitle2">Sources Used</Typography>
                    {msg.sources.map((source, i) => (
                      <Paper
                        key={i}
                        sx={{
                          p: 1.5,
                          mt: 1,
                          bgcolor: "#111",
                          color: "white",
                        }}
                      >
                        <Typography variant="body2" sx={{ fontWeight: 700 }}>
                          {source.plant_name}
                        </Typography>
                        <Typography variant="caption">
                          Distance: {source.distance.toFixed(4)}
                        </Typography>
                      </Paper>
                    ))}
                  </Box>
                )}
              </Box>
            </Box>
          ))}

          {loading && (
            <Box sx={{ display: "flex", justifyContent: "center", mt: 2 }}>
              <CircularProgress size={28} />
            </Box>
          )}
        </Paper>

        <Box sx={{ display: "flex", gap: 2, mt: 3 }}>
          <TextField
            fullWidth
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask about your plants..."
            variant="outlined"
            sx={{ bgcolor: "white", borderRadius: 1 }}
          />

          <Button variant="contained" color="success" onClick={askQuestion}>
            Ask
          </Button>
        </Box>
      </Container>
    </Box>
  );
}

export default App;