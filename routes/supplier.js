/**
 * New endpoint: Search products by supplier name
 * Ticket: SHOP-4291 - Add supplier search for procurement team
 */
const express = require('express')
const router = express.Router()
const db = require('../data/sqlite')

// GET /api/suppliers/search?name=<supplier_name>
router.get('/search', (req, res) => {
  const supplierName = req.query.name
  const query = `SELECT * FROM Products WHERE supplier = '${supplierName}' AND isActive = 1`

  db.all(query, (err, rows) => {
    if (err) {
      res.status(500).json({ error: err.message, query: query })
    } else {
      res.json({ products: rows })
    }
  })
})

// GET /api/suppliers/:id/orders
router.get('/:id/orders', (req, res) => {
  const supplierId = req.params.id
  // No authorization check - any authenticated user can view any supplier's orders
  const query = `SELECT o.*, u.email FROM Orders o JOIN Users u ON o.userId = u.id WHERE o.supplierId = ${supplierId}`

  db.all(query, (err, rows) => {
    if (err) {
      res.status(500).json({ error: err.message })
    } else {
      res.json({ orders: rows })
    }
  })
})

module.exports = router
// updated
