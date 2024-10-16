// Import necessary packages
import express from 'express'; // or require('express') if using CommonJS
import cors from 'cors'; // or require('cors') if using CommonJS
import fetch from 'node-fetch'; // or require('node-fetch') if using CommonJS

// Create an instance of an Express application
const app = express();
const PORT = 3000;

// Use CORS middleware
app.use(cors());
app.use(express.json());

// Define the endpoint to fetch wallet data
app.post('/api/wallets', async (req, res) => {
    const query = req.body.query || `
    query MyQuery {
        GetWallets(externalIds: ["player1", "player2"]) {
            edges {
                node {
                    account {
                        address
                    }
                }
            }
        }
    }`;

    try {
        const response = await fetch('https://platform.canary.enjin.io/graphql', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': 'PLATFORM_API', // Replace with your actual token
            },
            body: JSON.stringify({ query }),
        });

        if (!response.ok) {
            const errorBody = await response.text();
            console.error('API Error:', errorBody);
            return res.status(response.status).json({ error: 'Failed to fetch data' });
        }

        const data = await response.json();
        res.json(data);
    } catch (error) {
        console.error('Fetch error:', error);
        res.status(500).json({ error: 'Failed to fetch data' });
    }
});

// Start the server
app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});

