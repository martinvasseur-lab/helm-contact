# Helm Product API

Flask REST API for product and category management.

Base URL: `http://localhost:5003`

In `TEST_MODE`, use `admin-token` or `user-token` as Bearer tokens.

---

## Permissions matrix

| Action                            | Anonymous | User (10% off) | Admin |
|-----------------------------------|:---------:|:--------------:|:-----:|
| Lister les produits               | ✓         | ✓              | ✓     |
| Lister les catégories             | ✓         | ✓              | ✓     |
| Créer un produit                  | ✗         | ✗              | ✓     |
| Modifier un produit               | ✗         | ✗              | ✓     |
| Supprimer un produit              | ✗         | ✗              | ✓     |

---

## Products

### List all products

```bash
# Tous les produits (anonyme)
curl http://localhost:5003/product/list

# Filtrés par catégorie
curl "http://localhost:5003/product/list?categories=travel"

# User — réduction 10% appliquée
curl http://localhost:5003/product/list \
  -H "Authorization: Bearer user-token"

# User — filtrés par catégorie avec réduction
curl "http://localhost:5003/product/list?categories=travel" \
  -H "Authorization: Bearer user-token"

# Admin — prix plein
curl http://localhost:5003/product/list \
  -H "Authorization: Bearer admin-token"
```

### Create a product (admin only)

```bash
curl -X POST http://localhost:5003/product/create \
  -H "Authorization: Bearer admin-token" \
  -H "Content-Type: application/json" \
  -d '{"name": "Helm Classic", "price": 99.90, "description": "A great helmet", "categories": ["road", "travel"]}'
```

### Update a product (admin only)

```bash
curl -X PUT http://localhost:5003/product/1 \
  -H "Authorization: Bearer admin-token" \
  -H "Content-Type: application/json" \
  -d '{"price": 89.90, "categories": ["road"]}'
```

### Delete a product (admin only)

```bash
curl -X DELETE http://localhost:5003/product/1 \
  -H "Authorization: Bearer admin-token"
```

---

## Categories

### List all categories

```bash
curl http://localhost:5003/product/categories
```

