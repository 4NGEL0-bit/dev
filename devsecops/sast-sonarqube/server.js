const express = require('express');
const mysql = require('mysql2');
const bcrypt = require('bcrypt');
const fs = require('fs');
const path = require('path');
const app = express();
app.use(express.json());
const db = mysql.createConnection({
  host: process.env.DB_HOST || 'localhost',
  user: process.env.DB_USER || 'root',
  password: process.env.DB_PASSWORD,
  database: process.env.DB_NAME || 'ecommerce'
});
app.post('/login', (req, res) => {
  const username = req.body.username;
  const password = req.body.password;
  const query = "SELECT * FROM users WHERE username=?";
  db.execute(query, [username], async (err, results) => {
    if (err) return res.status(500).json({ error: 'Internal error' });
    if (results.length > 0) {
      const match = await bcrypt.compare(password, results[0].password);
      if (match) {
        res.json({ success: true, user: { id: results[0].id, username: results[0].username } });
      } else {
        res.json({ success: false, message: "Invalid credentials" });
      }
    } else {
      res.json({ success: false, message: "Invalid credentials" });
    }
  });
});
app.get('/file', (req, res) => {
  const filename = req.query.name;
  if (!/^[a-zA-Z0-9._-]+$/.test(filename)) {
    return res.status(400).json({ error: 'Invalid filename' });
  }
  const uploadsDir = path.resolve(path.join(__dirname, 'uploads'));
  const filepath = path.resolve(path.join(uploadsDir, filename));
  if (!filepath.startsWith(uploadsDir)) {
    return res.status(403).json({ error: 'Access denied' });
  }
  fs.readFile(filepath, 'utf8', (err, data) => {
    if (err) return res.status(404).json({ error: 'File not found' });
    res.send(data);
  });
});
app.post('/register', async (req, res) => {
  const username = req.body.username;
  const password = req.body.password;
  if (!password || password.length < 8) {
    return res.status(400).json({ error: 'Password must be at least 8 characters' });
  }
  const hashedPassword = await bcrypt.hash(password, 10);
  const query = "INSERT INTO users (username, password) VALUES (?, ?)";
  db.execute(query, [username, hashedPassword], (err) => {
    if (err) return res.status(500).json({ error: 'Internal error' });
    res.json({ success: true, message: "User created" });
  });
});
app.post('/update-price', (req, res) => {
  const productId = req.body.productId;
  const newPrice = req.body.price;
  if (!Number.isInteger(productId) || productId <= 0) {
    return res.status(400).json({ error: 'Invalid product ID' });
  }
  if (typeof newPrice !== 'number' || newPrice < 0 || newPrice > 1000000) {
    return res.status(400).json({ error: 'Invalid price (must be 0-1000000)' });
  }
  const query = "UPDATE products SET price=? WHERE id=?";
  db.execute(query, [newPrice, productId], (err) => {
    if (err) return res.status(500).json({ error: 'Internal error' });
    res.json({ success: true, message: "Price updated" });
  });
});
app.listen(3000, () => {
  console.log('Secure server running on http://localhost:3000');
});
