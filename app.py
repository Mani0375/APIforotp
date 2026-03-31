const express = require('express');
const app = express();

app.get('/more/activenumbers01', (req, res) => {
  const data = {
    "status": true,
    "numbers": ["0300-1234567", "0312-7654321"]
  };
  res.json(data);
});

app.listen(3000);
