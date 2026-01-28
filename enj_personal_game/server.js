// Import necessary packages
import express from 'express'; // or require('express') if using CommonJS
import cors from 'cors'; // or require('cors') if using CommonJS
import fetch from 'node-fetch'; // or require('node-fetch') if using CommonJS
import { logError } from './log.js'

// Create an instance of an Express application
const app = express();
const PORT = process.env.PORT || 3000;

// Resolve API endpoint and token based on PLATFORM_NETWORK env (canary/mainnet)
const network = (process.env.PLATFORM_NETWORK || 'canary').toLowerCase();
const endpoint = network === 'mainnet' ? 'https://platform.enjin.io/graphql' : 'https://platform.canary.enjin.io/graphql';
const platformToken = network === 'mainnet' ? (process.env.PLATFORM_TOKEN_MAINNET || process.env.PLATFORM_TOKEN) : (process.env.PLATFORM_TOKEN_CANARY || process.env.PLATFORM_TOKEN);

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
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': platformToken, // token resolved from env
            },
            body: JSON.stringify({ query }),
        });
        if (!response.ok) {
            const errorBody = await response.text();
            logError('API Error fetching wallets', { status: response.status, body: errorBody });
            return res.status(response.status).json({ error: 'Failed to fetch data' });
        }

        const data = await response.json();
        res.json(data);
    } catch (error) {
        logError('Fetch error in /api/wallets', error, { body: req.body });
        res.status(500).json({ error: 'Failed to fetch data' });
    }
});

// Start the server
app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});

