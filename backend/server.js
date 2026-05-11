const express = require("express");   // ✅ add this
const mongoose = require("mongoose");
const cors = require("cors");

const app = express();

// middleware
app.use(cors());
app.use(express.json());

// database connection
mongoose.connect("mongodb://127.0.0.1:27017/resumeDB")
  .then(() => console.log("MongoDB Connected"))
  .catch(err => console.log(err));

// routes
const authRoutes = require("./routes/auth");
app.use("/api", authRoutes);

// start server
app.listen(5000, () => {
  console.log("Server running on port 5000");
});

mongoose.connection.once("open", async () => {
  console.log("MongoDB Connected");

  const users = await mongoose.connection.db.collection("users").find().toArray();

  console.log(users);
});