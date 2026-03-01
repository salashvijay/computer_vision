"""Computer Vision UI Routes"""
from flask import Blueprint, render_template, redirect, url_for, session

ui_bp = Blueprint('ui', __name__)

def require_login(f):
    import functools
    @functools.wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session: return redirect(url_for('ui.login'))
        return f(*args, **kwargs)
    return decorated

@ui_bp.route('/')
def index(): return redirect(url_for('ui.dashboard'))

@ui_bp.route('/login')
def login(): return render_template('login.html')

@ui_bp.route('/dashboard')
@require_login
def dashboard(): return render_template('dashboard.html')

@ui_bp.route('/images')
@require_login
def images(): return render_template('images.html')

@ui_bp.route('/detections')
@require_login
def detections(): return render_template('detections.html')

@ui_bp.route('/analytics')
@require_login
def analytics(): return render_template('analytics.html')

@ui_bp.route('/profile')
@require_login
def profile(): return render_template('profile.html')
