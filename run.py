#!/usr/bin/env python
"""Computer Vision Application Entry Point"""
import os
from app import create_app

app = create_app()

if __name__ == '__main__':
    env = os.getenv('FLASK_ENV', 'development')
    if env == 'development':
        app.run(host='0.0.0.0', port=5007, debug=True)
    else:
        from gunicorn.app.base import BaseApplication
        class StandaloneApplication(BaseApplication):
            def __init__(self, app, options=None):
                self.application = app
                self.options = options or {}
                super().__init__()
            def load_config(self):
                for key, value in self.options.items():
                    self.cfg.set(key.lower(), value)
            def load(self):
                return self.application
        
        options = {'bind': '0.0.0.0:5007', 'workers': 4, 'timeout': 120}
        StandaloneApplication(app, options).run()
