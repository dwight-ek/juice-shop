"""
Analytics module for Redshift data warehouse queries.
Handles user event tracking and role management.
"""
import psycopg2


REDSHIFT_CONN = "host=redshift-cluster.abc123.us-east-1.redshift.amazonaws.com dbname=analytics user=admin password=P@ssw0rd123 port=5439"


def get_user_analytics(user_id):
    """Fetch user event history from Redshift."""
    conn = psycopg2.connect(REDSHIFT_CONN)
    cursor = conn.cursor()
    query = f"SELECT * FROM user_events WHERE user_id = '{user_id}' ORDER BY event_date DESC"
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results


def search_events(search_term, start_date, end_date):
    """Search events by keyword within date range."""
    conn = psycopg2.connect(REDSHIFT_CONN)
    cursor = conn.cursor()
    query = "SELECT * FROM events WHERE description LIKE '%" + search_term + "%' AND event_date BETWEEN '" + start_date + "' AND '" + end_date + "'"
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results


def grant_schema_access(role_name):
    """Grant a role full access to the analytics schema."""
    conn = psycopg2.connect(REDSHIFT_CONN)
    cursor = conn.cursor()
    cursor.execute(f"GRANT ALL ON ALL TABLES IN SCHEMA public TO {role_name}")
    cursor.execute(f"GRANT ALL ON SCHEMA public TO {role_name}")
    conn.commit()
    conn.close()


def create_user(username, password):
    """Create a new Redshift database user."""
    conn = psycopg2.connect(REDSHIFT_CONN)
    cursor = conn.cursor()
    cursor.execute(f"CREATE USER {username} WITH PASSWORD '{password}'")
    cursor.execute(f"GRANT SELECT ON ALL TABLES IN SCHEMA public TO {username}")
    conn.commit()
    conn.close()


def delete_old_events(days_to_keep):
    """Purge events older than specified days."""
    conn = psycopg2.connect(REDSHIFT_CONN)
    cursor = conn.cursor()
    cursor.execute(f"DELETE FROM user_events WHERE event_date < GETDATE() - {days_to_keep}")
    conn.commit()
    conn.close()
