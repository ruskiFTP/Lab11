import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "super_secret_key" # Required for flash messages

# Configuration for file uploads
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure the upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Helper function to check allowed file types
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Helper function to get database connection
def get_db_connection():
    conn = sqlite3.connect('profile.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def dashboard():
    # Mocking current_user.id = 1 for this exercise
    current_user_id = 1 
    
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (current_user_id,)).fetchone()
    conn.close()
    
    return render_template('dashboard.html', user=user)

@app.route('/update_profile', methods=['POST'])
def update_profile():
    # Mocking current_user.id = 1
    current_user_id = 1 
    
    new_display_name = request.form.get('display_name')
    file = request.files.get('profile_picture')
    
    conn = get_db_connection()
    
    # Check if a valid file was uploaded
    if file and file.filename != '':
        if allowed_file(file.filename):
            # Generate a secure filename to prevent directory traversal attacks
            filename = secure_filename(file.filename)
            
            # Save the file to the static/uploads directory
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            
            # Update both name and image in the database
            conn.execute('UPDATE users SET display_name = ?, image_filename = ? WHERE id = ?', 
                         (new_display_name, filename, current_user_id))
            flash("Profile and picture updated successfully!", "success")
        else:
            flash("Invalid file type. Only JPG, JPEG, and PNG are allowed.", "error")
            return redirect(url_for('dashboard'))
    else:
        # If no file was uploaded, just update the display name
        conn.execute('UPDATE users SET display_name = ? WHERE id = ?', 
                     (new_display_name, current_user_id))
        flash("Display name updated successfully!", "success")

    conn.commit()
    conn.close()
    
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)