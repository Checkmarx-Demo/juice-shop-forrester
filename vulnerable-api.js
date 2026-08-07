// VULNERABLE ENDPOINT: Insecure Direct Object Reference (IDOR) 
app.get('/api/orders/:id', (req, res) => { 
    const { id } = req.params; 
 
    // VULNERABILITY: Missing ownership check (intentionally omitted for testing purposes) 
    // Any authenticated (or even unauthenticated) caller can fetch ANY order by 
    // guessing/incrementing the ID, regardless of which user it belongs to. 
    // A real implementation must verify order.user_id === currentUser.id before returning it. 
    db.get('SELECT * FROM orders WHERE id = ?', [id], (err, row) => { 
        if (err) { 
            res.status(500).json({ error: 'Internal server error' }); 
        } else if (row) { 
            res.json(row); 
        } else { 
            res.status(404).json({ error: 'Order not found' }); 
        }  
    }); 
}); 