#!/bin/sh
python app.py
#!/bin/sh
echo "Running import script..."
python import_json_to_postgres.py || true
echo "Starting app..."
exec python app.py
