// server.js - Application E-commerce VULNERABLE
// THIS CODE HAS 5 INTENTIONAL SECURITY VULNERABILITIES

const express = require('express');
const mysql = require('mysql2');
const crypto = require('crypto');
const fs = require('fs');
const path = require('path');

const app = express();
app.use(express.json());

// VULNERABILITY 1: Hardcoded Credentials (CWE-798)
const db = mysql.createConnection({
  host: 'localhost',
  user: 'root',
  password: 'password123',
  database: 'ecommerce'
});

// VULNERABILITY 2: SQL Injection (CWE-89)
app.post('/login', (req, res) => {
  const username = req.body.username;
  const password = req.body.password;
  
  const query = "SELECT * FROM users WHERE username='" + username + 
                "' AND password='" + password + "'";
  
  db.execute(query, (err, results) => {
    if (err) return res.status(500).json({ error: err.message });
    if (results.length > 0) {
      res.json({ success: true, user: results[0] });
    } else {
      res.json({ success: false, message: "Login failed" });
    }
  });
});

// VULNERABILITY 3: Path Traversal (CWE-22)
app.get('/file', (req, res) => {
  const filename = req.query.name;
  const filepath = path.join(__dirname, 'uploads', filename);
  
  fs.readFile(filepath, 'utf8', (err, data) => {
    if (err) return res.status(404).json({ error: 'File not found' });
    res.send(data);
  });
});

// VULNERABILITY 4: Weak Cryptography - MD5 (CWE-327)
app.post('/register', (req, res) => {
  const username = req.body.username;
  const password = req.body.password;
  
  const hashedPassword = crypto.createHash('md5')
                               .update(password)
                               .digest('hex');
  
  const query = "INSERT INTO users (username, password) VALUES (?, ?)";
  db.execute(query, [username, hashedPassword], (err) => {
    if (err) return res.status(500).json({ error: err.message });
    res.json({ success: true, message: "User created" });
  });
});

// VULNERABILITY 5: No Input Validation (CWE-20)
app.post('/update-price', (req, res) => {
  const productId = req.body.productId;
  const newPrice = req.body.price;
  
  const query = "UPDATE products SET price=? WHERE id=?";
  db.execute(query, [newPrice, productId], (err) => {
    if (err) return res.status(500).json({ error: err.message });
    res.json({ success: true, message: "Price updated" });
  });
});

app.listen(3000, () => {
  console.log('Server running on http://localhost:3000');
});
