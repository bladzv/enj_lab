async function submitBet() {
    const player1 = document.getElementById('player1').value;
    const player2 = document.getElementById('player2').value;

    const query = `
    query MyQuery {
        GetWallets(externalIds: ["${player1}", "${player2}"]) {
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
        const response = await fetch('http://192.168.254.176:3000/api/wallets', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ query }),
        });

        const data = await response.json();
        
        if (data && data.data && data.data.GetWallets) {
            const wallets = data.data.GetWallets.edges;
            const address1 = wallets[0] ? wallets[0].node.account.address : 'Not Found';
            const address2 = wallets[1] ? wallets[1].node.account.address : 'Not Found';

            document.getElementById('wallet1').innerText = address1;
            document.getElementById('wallet2').innerText = address2;
        } else {
            console.error('Unexpected response structure:', data);
            document.getElementById('wallet1').innerText = 'Error: No wallets found';
            document.getElementById('wallet2').innerText = 'Error: No wallets found';
        }
    } catch (error) {
        console.error('Error fetching wallet addresses:', error);
        document.getElementById('wallet1').innerText = 'Error fetching data';
        document.getElementById('wallet2').innerText = 'Error fetching data';
    }
}

