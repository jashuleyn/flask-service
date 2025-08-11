from flask import Flask, request, jsonify
from geopy.distance import geodesic
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Default warehouse coordinates (Makati, Philippines)
WAREHOUSE_COORDS = (14.5995, 120.9842)

@app.route('/')
def root():
    return jsonify({"ok": True, "service": "proximity", "version": 1})

@app.route('/check_proximity', methods=['POST'])
def check_proximity():
    data = request.get_json(force=True)
    
    # Accept either explicit warehouse coords or use default
    wh = tuple(data.get('warehouse', WAREHOUSE_COORDS))
    dl = tuple(data['delivery'])
    radius = float(data.get('radius', 250))
    
    distance_m = geodesic(wh, dl).meters
    
    return jsonify({
        'distance': round(distance_m, 2),
        'within_range': distance_m <= radius,
        'warehouse': {'lat': wh[0], 'lng': wh[1]},
        'delivery': {'lat': dl[0], 'lng': dl[1]},
        'radius': radius
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)