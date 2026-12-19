const express = require('express');
const app = express();
const PORT = 3000;

app.use(express.urlencoded({ extended: true }));
app.use(express.json());

// ============ DATABASE (stored in memory) ============
let contacts = [
  { id: 1, name: 'John Doe', phone: '555-1234', email: 'john@email.com' },
  { id: 2, name: 'Jane Smith', phone: '555-5678', email: 'jane@email.com' },
];
let nextId = 3;

// ============ FRONTEND ============
app.get('/', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
      <title>Contact Book</title>
      <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }

        body {
          font-family: 'Segoe UI', Arial, sans-serif;
          background: linear-gradient(135deg, #0c0c1d, #1a1a3e);
          color: #eee;
          min-height: 100vh;
          padding: 30px 20px;
        }

        .container {
          max-width: 600px;
          margin: 0 auto;
        }

        h1 {
          text-align: center;
          font-size: 2.2rem;
          margin-bottom: 8px;
          color: #00d4ff;
        }

        .subtitle {
          text-align: center;
          color: #666;
          margin-bottom: 30px;
          font-size: 0.95rem;
        }

        /* --- FORM --- */
        .form-card {
          background: #12122a;
          border-radius: 12px;
          padding: 24px;
          margin-bottom: 30px;
          border: 1px solid #222;
        }

        .form-card h2 {
          margin-bottom: 16px;
          font-size: 1.1rem;
          color: #00d4ff;
        }

        .form-row {
          display: flex;
          gap: 10px;
          margin-bottom: 10px;
        }

        .form-row input {
          flex: 1;
          padding: 11px 14px;
          border: 1px solid #333;
          border-radius: 8px;
          font-size: 0.95rem;
          background: #0c0c1d;
          color: #eee;
          outline: none;
          transition: border 0.2s;
        }

        .form-row input:focus {
          border-color: #00d4ff;
        }

        .form-row input::placeholder { color: #555; }

        .btn-add {
          width: 100%;
          padding: 12px;
          background: #00d4ff;
          color: #000;
          border: none;
          border-radius: 8px;
          font-size: 1rem;
          font-weight: bold;
          cursor: pointer;
          transition: background 0.2s;
          margin-top: 4px;
        }

        .btn-add:hover { background: #00b8d9; }

        /* --- CONTACT LIST --- */
        .contact-card {
          background: #12122a;
          border: 1px solid #222;
          border-radius: 12px;
          padding: 16px 20px;
          margin-bottom: 12px;
          transition: transform 0.15s, border-color 0.2s;
        }

        .contact-card:hover {
          transform: translateY(-2px);
          border-color: #00d4ff;
        }

        .contact-top {
          display: flex;
          justify-content: space-between;
          align-items: flex-start;
        }

        .contact-info h3 {
          font-size: 1.1rem;
          margin-bottom: 4px;
        }

        .contact-info p {
          font-size: 0.85rem;
          color: #888;
          margin-bottom: 2px;
        }

        .contact-info span {
          color: #aaa;
        }

        .contact-actions {
          display: flex;
          gap: 8px;
        }

        .btn {
          padding: 6px 14px;
          border: none;
          border-radius: 6px;
          cursor: pointer;
          font-size: 0.82rem;
          font-weight: bold;
          transition: opacity 0.2s;
        }

        .btn:hover { opacity: 0.75; }
        .btn-edit { background: #f0a500; color: #000; }
        .btn-delete { background: #ff4757; color: #fff; }

        .empty {
          text-align: center;
          color: #444;
          margin-top: 50px;
          font-size: 1.1rem;
        }

        .count {
          text-align: center;
          color: #444;
          font-size: 0.85rem;
          margin-top: 20px;
        }
      </style>
    </head>
    <body>
      <div class="container">
        <h1>📒 Contact Book</h1>
        <p class="subtitle">Your personal contact manager</p>

        <!-- ADD / EDIT FORM -->
        <div class="form-card">
          <h2 id="formTitle">➕ Add New Contact</h2>
          <input type="hidden" id="editId" value="" />
          <div class="form-row">
            <input type="text" id="nameInput" placeholder="Full Name" />
          </div>
          <div class="form-row">
            <input type="text" id="phoneInput" placeholder="Phone Number" />
            <input type="email" id="emailInput" placeholder="Email Address" />
          </div>
          <button class="btn-add" id="submitBtn" onclick="handleSubmit()">Add Contact</button>
        </div>

        <!-- CONTACT LIST -->
        <div id="contactList"></div>
        <p class="count" id="countText"></p>
      </div>

      <script>

        // ---- LOAD CONTACTS (READ) ----
        async function loadContacts() {
          const res = await fetch('/api/contacts');
          const contacts = await res.json();
          const list = document.getElementById('contactList');
          const countText = document.getElementById('countText');

          if (contacts.length === 0) {
            list.innerHTML = '<p class="empty">No contacts yet. Add your first one above!</p>';
            countText.textContent = '';
            return;
          }

          countText.textContent = contacts.length + ' contact' + (contacts.length === 1 ? '' : 's') + ' saved';

          list.innerHTML = contacts.map(function(c) {
            return '<div class="contact-card">' +
              '<div class="contact-top">' +
                '<div class="contact-info">' +
                  '<h3>' + c.name + '</h3>' +
                  '<p>📞 <span>' + c.phone + '</span></p>' +
                  '<p>✉️ <span>' + c.email + '</span></p>' +
                '</div>' +
                '<div class="contact-actions">' +
                  '<button class="btn btn-edit" onclick="startEdit(' + c.id + ')">Edit</button>' +
                  '<button class="btn btn-delete" onclick="deleteContact(' + c.id + ')">Delete</button>' +
                '</div>' +
              '</div>' +
            '</div>';
          }).join('');
        }

        // ---- ADD or UPDATE (CREATE / UPDATE) ----
        async function handleSubmit() {
          var name = document.getElementById('nameInput').value.trim();
          var phone = document.getElementById('phoneInput').value.trim();
          var email = document.getElementById('emailInput').value.trim();
          var editId = document.getElementById('editId').value;

          if (!name || !phone || !email) {
            alert('Please fill in all 3 fields!');
            return;
          }

          if (editId) {
            // UPDATE
            await fetch('/api/contacts/' + editId, {
              method: 'PUT',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ name: name, phone: phone, email: email })
            });
            cancelEdit();
          } else {
            // CREATE
            await fetch('/api/contacts', {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ name: name, phone: phone, email: email })
            });
          }

          document.getElementById('nameInput').value = '';
          document.getElementById('phoneInput').value = '';
          document.getElementById('emailInput').value = '';
          loadContacts();
        }

        // ---- FILL FORM FOR EDITING ----
        async function startEdit(id) {
          var res = await fetch('/api/contacts/' + id);
          var contact = await res.json();

          document.getElementById('nameInput').value = contact.name;
          document.getElementById('phoneInput').value = contact.phone;
          document.getElementById('emailInput').value = contact.email;
          document.getElementById('editId').value = id;
          document.getElementById('formTitle').textContent = '✏️ Edit Contact';
          document.getElementById('submitBtn').textContent = 'Save Changes';

          window.scrollTo({ top: 0, behavior: 'smooth' });
        }

        function cancelEdit() {
          document.getElementById('editId').value = '';
          document.getElementById('formTitle').textContent = '➕ Add New Contact';
          document.getElementById('submitBtn').textContent = 'Add Contact';
        }

        // ---- DELETE ----
        async function deleteContact(id) {
          if (!confirm('Delete this contact?')) return;
          await fetch('/api/contacts/' + id, { method: 'DELETE' });
          loadContacts();
        }

        // Enter key submits
        document.querySelectorAll('input').forEach(function(input) {
          input.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') handleSubmit();
          });
        });

        // Load on start
        loadContacts();
      </script>
    </body>
    </html>
  `);
});

// ============ API ROUTES (BACKEND) ============

// READ ALL
app.get('/api/contacts', (req, res) => {
  res.json(contacts);
});

// READ ONE
app.get('/api/contacts/:id', (req, res) => {
  const id = parseInt(req.params.id);
  const contact = contacts.find(c => c.id === id);
  if (!contact) return res.status(404).json({ error: 'Contact not found' });
  res.json(contact);
});

// CREATE
app.post('/api/contacts', (req, res) => {
  const { name, phone, email } = req.body;
  if (!name || !phone || !email) {
    return res.status(400).json({ error: 'All fields are required' });
  }
  const newContact = {
    id: nextId++,
    name: name.trim(),
    phone: phone.trim(),
    email: email.trim()
  };
  contacts.push(newContact);
  res.status(201).json(newContact);
});

// UPDATE
app.put('/api/contacts/:id', (req, res) => {
  const id = parseInt(req.params.id);
  const contact = contacts.find(c => c.id === id);
  if (!contact) return res.status(404).json({ error: 'Contact not found' });

  const { name, phone, email } = req.body;
  if (name) contact.name = name.trim();
  if (phone) contact.phone = phone.trim();
  if (email) contact.email = email.trim();
  res.json(contact);
});

// DELETE
app.delete('/api/contacts/:id', (req, res) => {
  const id = parseInt(req.params.id);
  const index = contacts.findIndex(c => c.id === id);
  if (index === -1) return res.status(404).json({ error: 'Contact not found' });

  contacts.splice(index, 1);
  res.json({ message: 'Contact deleted' });
});

// ============ START SERVER ============
app.listen(PORT, () => {
  console.log('');
  console.log('=================================');
  console.log('  SERVER IS RUNNING!');
  console.log('  Open: http://localhost:' + PORT);
  console.log('=================================');
  console.log('');
});