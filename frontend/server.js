const express = require("express");
const axios = require("axios");
const path = require("path");

const app = express();
const PORT = process.env.PORT || 3000;
const FLASK_BACKEND_URL =
  process.env.FLASK_BACKEND_URL || "http://backend:5000";

// Middleware
app.use(express.urlencoded({ extended: true }));
app.use(express.json());
app.use(express.static(path.join(__dirname, "public")));

// View engine
app.set("view engine", "ejs");
app.set("views", path.join(__dirname, "views"));

// GET - Render form
app.get("/", (req, res) => {
  res.render("index", { result: null, error: null, formData: null });
});

// POST - Submit form to Flask backend
app.post("/submit", async (req, res) => {
  const formData = req.body;

  try {
    const response = await axios.post(
      `${FLASK_BACKEND_URL}/process`,
      formData,
      {
        headers: { "Content-Type": "application/json" },
        timeout: 10000,
      }
    );

    res.render("index", {
      result: response.data,
      error: null,
      formData: formData,
    });
  } catch (err) {
    const errorMsg =
      err.response?.data?.error ||
      err.message ||
      "Failed to connect to backend.";
    res.render("index", {
      result: null,
      error: errorMsg,
      formData: formData,
    });
  }
});

// Health check
app.get("/health", (req, res) => {
  res.json({ status: "ok", service: "frontend" });
});

app.listen(PORT, () => {
  console.log(`Frontend running on http://localhost:${PORT}`);
  console.log(`Connected to Flask backend at: ${FLASK_BACKEND_URL}`);
});
