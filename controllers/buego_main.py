from odoo.http import request, route, Controller

from odoo import http
import json
from datetime import date, datetime
from odoo.tools import file_open


class BuegoController(Controller):
    @route("/buego", auth="public", website=True)
    def standalone_app(self):
        response = request.render(
            "buego.buego_app_template",
            {
                "session_info": request.env["ir.http"].get_frontend_session_info(),
            },
        )
        response.headers["Content-Security-Policy"] = (
            "default-src 'self' 'unsafe-inline' 'unsafe-eval'; img-src 'self' data:"
            " blob:;"
        )
        return response

    def _json_serializer(self, obj):
        """Serializa objetos que não são nativamente JSON, como datetime"""
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        return str(obj)
    def _get_manifest_data(self, portal):
        # Use the correct method name here
        data = portal._generate_schema_pwa() if hasattr(portal, '_generate_schema_pwa') else {}
        return data

    @http.route('/buego/health', type='json', auth='public', csrf=False)
    def check_health(self):
        """
        Returns True to verify that the server is reachable and responding.
        Using auth='public' allows unauthenticated users or offline PWA 
        sessions to reach the endpoint if they hit the server.
        """
        return True


        

    @http.route('/sw/buego/sw-service_worker.js', type='http', auth='public', methods=['GET'], readonly=True, csrf=False)
    def service_worker(self, **kwargs):
        # We need the scope to match the dynamic path of the portal
        # The browser checks 'Service-Worker-Allowed' against the registration scope
        response = request.make_response(
            self._get_service_worker_content(),
            [
                ('Content-Type', 'text/javascript'),
                ('Service-Worker-Allowed', '/'), 
                ('Cache-Control', 'no-cache, no-store, must-revalidate'),
            ]
        )
        return response
    

    def _get_service_worker_content(self):
        with file_open('buego/static/src/buego_app/service_worker.js') as f:
            return f.read()

       
    @http.route('/offline', type='http', auth='public', website=True)
    def offline_page(self, **kwargs):
        # This renders a simple template; ensure you define this template in your XML
        pass

    @http.route('/buego/manifest.json', type='http', csrf=False, auth='public', methods=['GET'], readonly=True)
    def manifest(self):
        icon_path512 = '/buego/static/description/buego-icon-512.png'
        icon_path192 = '/buego/static/description/buego-icon-192.png'        
        manifest = {
            "id": "1.0.0",
            "name": "Buego",
            "short_name": "buego",
            "scope": "/buego",
            "start_url": "/buego",
            "display": "standalone",
            "background_color": "#ffffff",
            "theme_color": "#ffffff",
            "icons": [
                {
                    "src": icon_path192,
                    "sizes": "192x192",
                    "type": "image/png",
                    "purpose": "any",
                },
                {
                    "src": icon_path512,
                    "sizes": "512x512",
                    "type": "image/png",
                    "purpose": "any"
                }
            ],
            "screenshots": [
                {
                    "src": "/buego/static/description/desktop.jpeg",
                    "sizes": "1920x1080",
                    "type": "image/jpeg",
                    "form_factor": "wide"
                },
                {
                    "src": "/buego/static/description/mobile.jpeg",
                    "sizes": "722x1300",
                    "type": "image/jpeg",
                    "form_factor": "narrow"
                }
            ]

        }
        return request.make_json_response(manifest)