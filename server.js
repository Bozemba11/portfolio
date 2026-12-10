// Simple Node.js Express server for Pris Portfolio contact form
const express = require('express');
const bodyParser = require('body-parser');
const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

// In-memory storage for contact messages (replace with database in production)
const messages = [];

// API endpoint for contact form
app.post('/api/contact', (req, res) => {
    const { name, email, message } = req.body;
    
    // Basic validation
    if (!name || !email || !message) {
        return res.status(400).json({ error: 'All fields are required' });
    }
    
    // Store the message
    const contactMessage = {
        id: Date.now(),
        name,
        email,
        message,
        createdAt: new Date().toISOString()
    };
    messages.push(contactMessage);
    
    console.log('Contact form submission:', contactMessage);
    
    res.status(200).json({ success: true, message: 'Message received successfully' });
});

// Serve static files (frontend)
app.use(express.static(__dirname));

// Handle 404 - send back index.html
app.get('*', (req, res) => {
    res.sendFile(__dirname + '/index.html');
});

app.listen(PORT, () => {
    console.log(`Pris Portfolio server running on port ${PORT}`);
});