const express = require('express');
const app = express();
const port = 3000;

app.get('/', (req, res) => {
  res.send('AI Dashboard API Active');
});

app.listen(port, () => {
  console.log(`Dashboard listening at http://localhost:${port}`);
});
