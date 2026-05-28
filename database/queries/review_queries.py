from database.db_connection import execute_query

# 5.4 Review Queries
def create_review(task_id, buddy_id, bro_id, rating, comment):
    query = """
        INSERT INTO reviews (task_id, buddy_id, bro_id, rating, comment)
        VALUES (%s, %s, %s, %s, %s)
    """
    execute_query(query, (task_id, buddy_id, bro_id, rating, comment), commit=True)
    
    # Update Bro's average rating
    from database.queries.user_queries import update_bro_rating
    update_bro_rating(bro_id)
    
    # Notify Bro
    from database.queries.user_queries import create_notification
    create_notification(bro_id, 'new_review', f"You received a {rating}-star review!")

def get_reviews_for_bro(bro_id):
    query = "SELECT * FROM reviews WHERE bro_id = %s ORDER BY created_at DESC"
    return execute_query(query, (bro_id,))

def get_review_by_task(task_id):
    query = "SELECT * FROM reviews WHERE task_id = %s"
    results = execute_query(query, (task_id,))
    return results[0] if results else None

def check_review_exists(task_id):
    query = "SELECT 1 FROM reviews WHERE task_id = %s"
    results = execute_query(query, (task_id,))
    return len(results) > 0
