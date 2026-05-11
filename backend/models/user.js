const mongoose = require("mongoose");

const userSchema = new mongoose.Schema({
  name: String,
  email: {
    type: String,
    unique: true,   // prevents duplicate users
  },
  password: String,
});

module.exports = mongoose.model("User", userSchema);