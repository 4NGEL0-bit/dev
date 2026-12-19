#!/bin/bash
exec > /var/log/user-data.log 2>&1
echo "========================================="
echo "  Starting Contact Book deployment..."
echo "========================================="

# Step 1: Update system
yum update -y

# Step 2: Install Node.js 16 directly (no NVM needed)
curl -fsSL https://rpm.nodesource.com/setup_16.x | bash -
yum install -y nodejs

# Verify
node --version
npm --version

# Step 3: Create app directory
mkdir -p /home/ec2-user/contact-book
cd /home/ec2-user/contact-book

# Step 4: Create package.json
cat > /home/ec2-user/contact-book/package.json << 'PKGJSON'
{
  "name": "contact-book",
  "version": "1.0.0",
  "main": "app.js",
  "scripts": {
    "start": "node app.js"
  },
  "dependencies": {
    "express": "^4.18.2"
  }
}
PKGJSON

# Step 5: Create tasks.js
cat > /home/ec2-user/contact-book/tasks.js << 'TASKSJS'
let tasks = [];
let nextId = 1;

function getAllTasks() {
  return tasks;
}

function getTaskById(id) {
  return tasks.find(t => t.id === parseInt(id));
}

function createTask(name, email, phone) {
  const task = { id: nextId++, name, email, phone };
  tasks.push(task);
  return task;
}

function updateTask(id, name, email, phone) {
  const index = tasks.findIndex(t => t.id === parseInt(id));
  if (index === -1) return null;
  tasks[index] = { id: parseInt(id), name, email, phone };
  return tasks[index];
}

function deleteTask(id) {
  const index = tasks.findIndex(t => t.id === parseInt(id));
  if (index === -1) return false;
  tasks.splice(index, 1);
  return true;
}

module.exports = { getAllTasks, getTaskById, createTask, updateTask, deleteTask };
TASKSJS

# Step 6: Create app.js
cat > /home/ec2-user/contact-book/app.js << 'APPJS'
const express = require('express');
const { getAllTasks, getTaskById, createTask, updateTask, deleteTask } = require('./tasks');

const app = express();
app.use(express.json());

app.get('/contacts', (req, res) => {
  res.json(getAllTasks());
});

app.get('/contacts/:id', (req, res) => {
  const task = getTaskById(req.params.id);
  if (!task) return res.status(404).json({ error: 'Contact not found' });
  res.json(task);
});

app.post('/contacts', (req, res) => {
  const { name, email, phone } = req.body;
  if (!name || !email || !phone) {
    return res.status(400).json({ error: 'Name, email and phone are required' });
  }
  const task = createTask(name, email, phone);
  res.status(201).json(task);
});

app.put('/contacts/:id', (req, res) => {
  const { name, email, phone } = req.body;
  const task = updateTask(req.params.id, name, email, phone);
  if (!task) return res.status(404).json({ error: 'Contact not found' });
  res.json(task);
});

app.delete('/contacts/:id', (req, res) => {
  const result = deleteTask(req.params.id);
  if (!result) return res.status(404).json({ error: 'Contact not found' });
  res.json({ message: 'Contact deleted successfully' });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, '0.0.0.0', () => {
  console.log('Contact Book running on port ' + PORT);
});
APPJS

# Step 7: Install dependencies
cd /home/ec2-user/contact-book
npm install

# Step 8: Fix permissions
chown -R ec2-user:ec2-user /home/ec2-user/contact-book

# Step 9: Start the app
node /home/ec2-user/contact-book/app.js &
echo "App started! PID: $!"

echo "========================================="
echo "  Deployment Complete!"
echo "========================================="