// tasks.test.js - Automated tests

const {
  getAllContacts,
  getContactById,
  addContact,
  updateContact,
  deleteContact,
  resetContacts
} = require('./tasks');

// Reset before each test
beforeEach(() => {
  resetContacts();
});

// TEST 1: Add a contact
test('Should add a new contact', () => {
  const contact = addContact('Ali Hassan', '06-1234', 'ali@email.com');
  expect(contact).toHaveProperty('id');
  expect(contact.name).toBe('Ali Hassan');
  expect(contact.phone).toBe('06-1234');
  expect(contact.email).toBe('ali@email.com');
  expect(getAllContacts()).toHaveLength(1);
});

// TEST 2: Cannot add empty contact
test('Should not add contact with empty fields', () => {
  expect(() => addContact('', '123', 'test@email.com')).toThrow();
  expect(() => addContact('Name', '', 'test@email.com')).toThrow();
  expect(() => addContact('Name', '123', '')).toThrow();
  expect(getAllContacts()).toHaveLength(0);
});

// TEST 3: Get all contacts
test('Should return all contacts', () => {
  addContact('Person 1', '111', 'p1@email.com');
  addContact('Person 2', '222', 'p2@email.com');
  addContact('Person 3', '333', 'p3@email.com');
  expect(getAllContacts()).toHaveLength(3);
});

// TEST 4: Delete a contact
test('Should delete an existing contact', () => {
  const contact = addContact('To Delete', '999', 'delete@email.com');
  deleteContact(contact.id);
  expect(getAllContacts()).toHaveLength(0);
});

// TEST 5: Cannot delete non-existing contact
test('Should throw error when deleting non-existing contact', () => {
  expect(() => deleteContact(999)).toThrow('Contact not found');
});

// TEST 6: Update a contact
test('Should update a contact', () => {
  const contact = addContact('Old Name', '000', 'old@email.com');
  const updated = updateContact(contact.id, 'New Name', '111', 'new@email.com');
  expect(updated.name).toBe('New Name');
  expect(updated.phone).toBe('111');
  expect(updated.email).toBe('new@email.com');
});