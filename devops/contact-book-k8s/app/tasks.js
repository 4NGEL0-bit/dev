// tasks.js - Business logic separated for testing

let contacts = [
  { id: 1, name: 'John Doe', phone: '555-1234', email: 'john@email.com' },
  { id: 2, name: 'Jane Smith', phone: '555-5678', email: 'jane@email.com' },
];
let nextId = 3;

function getAllContacts() {
  return contacts;
}

function getContactById(id) {
  const contact = contacts.find(c => c.id === parseInt(id));
  if (!contact) throw new Error('Contact not found');
  return contact;
}

function addContact(name, phone, email) {
  if (!name || !phone || !email) {
    throw new Error('All fields are required');
  }
  if (name.trim() === '' || phone.trim() === '' || email.trim() === '') {
    throw new Error('Fields cannot be empty');
  }
  const newContact = {
    id: nextId++,
    name: name.trim(),
    phone: phone.trim(),
    email: email.trim()
  };
  contacts.push(newContact);
  return newContact;
}

function updateContact(id, name, phone, email) {
  const contact = contacts.find(c => c.id === parseInt(id));
  if (!contact) throw new Error('Contact not found');
  if (name) contact.name = name.trim();
  if (phone) contact.phone = phone.trim();
  if (email) contact.email = email.trim();
  return contact;
}

function deleteContact(id) {
  const index = contacts.findIndex(c => c.id === parseInt(id));
  if (index === -1) throw new Error('Contact not found');
  contacts.splice(index, 1);
  return true;
}

function resetContacts() {
  contacts = [];
  nextId = 1;
}

module.exports = {
  getAllContacts,
  getContactById,
  addContact,
  updateContact,
  deleteContact,
  resetContacts
};