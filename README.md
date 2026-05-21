# Venezuela - Cities Location (l10n_ve_location_cities)

Professional Odoo 19 module that adds and loads 31 primary Venezuelan cities to the existing model `res.country.city` and integrates them seamlessly with the Contacts and Partner address structures.

---

## Features
1. **Master Data Load**: Pre-populates 31 principal Venezuelan cities (e.g., Caracas, Maracaibo, Valencia, etc.) with correct linkages to their corresponding Venezuelan states.
2. **Stable XML IDs**: Prevents duplicates during installation or subsequent upgrades by utilizing stable XML IDs mapped to the base state records of `l10n_ve_location`.
3. **Optional Contacts Fields**: Modifies the base contact view (inherited from `l10n_ve_location`) to make `municipality` and `parish_id` optional fields.
4. **Intelligent Sync Handlers**: Implements automatic, dynamic synchronization via `@api.onchange` in partners and cities (selecting a city automatically pre-fills state, municipality, and parish).

---

## Installation & Deployment

### 1. Copy the module to your Odoo addons path
Copy the `l10n_ve_location_cities` directory into your active Odoo custom addons directory.
If you are deploying to the `techstop.com.ve.v19` instance, copy the files to the host mount path:
```bash
/mnt/instances/techstop.com.ve.v19/addons/
```

### 2. Update the App List in Odoo
You can update Odoo's app list through the user interface by enabling **Developer Mode** and clicking **Update Apps List** under the Apps menu, or from the CLI inside the container:
```bash
docker exec -u odoo techstop.com.ve.v19 odoo -c /etc/odoo/odoo.conf -u base --stop-after-init
```

### 3. Install the module
To install via the command line interface:
```bash
docker exec -u odoo techstop.com.ve.v19 odoo -c /etc/odoo/odoo.conf -i l10n_ve_location_cities -d techstop_db --stop-after-init
```

---

## Technical Verification

To verify that the module is installed correctly and has populated all 31 cities correctly without duplicates, run the Odoo python shell:

```bash
docker exec -it techstop.com.ve.v19 odoo shell -c /etc/odoo/odoo.conf -d <your_database>
```

Then run the following Python queries:

```python
# 1. Total cities loaded in Venezuela
cities = env['res.country.city'].search([('country_id.code', '=', 'VE')])
print(f"Total Venezuelan cities loaded: {len(cities)}")

# 2. Print all cities with their respective states
for city in cities:
    print(f"City: {city.name} | State: {city.state_id.name} | Country: {city.country_id.name}")

# 3. Check for duplicates (name, country, state combination)
duplicates = env['res.country.city'].read_group(
    domain=[('country_id.code', '=', 'VE')],
    fields=['name', 'state_id', 'country_id'],
    groupby=['name', 'state_id', 'country_id']
)
dup_cities = [d for d in duplicates if d['__count'] > 1]
print(f"Duplicate combinations found: {len(dup_cities)}")

# 4. Check that res.partner fields are accessible
partner = env['res.partner'].new()
print(f"res.partner city_id field exists: {'city_id' in partner._fields}")
print(f"res.partner municipality field exists: {'municipality' in partner._fields}")
print(f"res.partner parish_id field exists: {'parish_id' in partner._fields}")
```

---

## Portability & Safety
- **No hardcoded databases**: Dependencies are resolved purely at the Odoo ORM / XML ID layer, making it 100% agnostic of container names, hostnames, and database names.
- **ORM-Compliant**: No direct SQL injection used to register master data. All data is registered natively with XML elements which respects database constraint layers.
- **Upgradeable**: Updating this module will safely override records matching the XML IDs without duplicating entries.
