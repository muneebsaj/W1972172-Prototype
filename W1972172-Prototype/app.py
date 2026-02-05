from flask import Flask, render_template, request, jsonify
from error_codes import error_codes

app = Flask(__name__)

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Chat endpoint
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message', '')
    
    response = get_response(message)
    
    return jsonify({'response': response})

# Get bot response
def get_response(message):
    msg = message.lower()

    # Check for error codes in database
    for code in error_codes:
        if code in msg:
            error = error_codes[code]
            return error['brand'] + " Error: " + error['name'] + "\n\nSolution:\n" + error['solution']

    # Check for common problems
    if 'slow' in msg:
        return "Laptop running slow?\n\n1. Restart your laptop\n2. Check Task Manager\n3. Disable startup programs\n4. Run Disk Cleanup"

    if 'wifi' in msg or 'internet' in msg:
        return "WiFi issues?\n\n1. Restart your router\n2. Forget network and reconnect\n3. Update network drivers"

    if 'battery' in msg:
        return "Battery draining fast?\n\n1. Lower brightness\n2. Close background apps\n3. Enable battery saver"

    if 'display' in msg or 'screen' in msg:
        return "Display problems?\n\n1. Update graphics drivers\n2. Check display settings\n3. Try external monitor"

    if 'keyboard' in msg:
        return "Keyboard issues?\n\n1. Restart laptop\n2. Update drivers\n3. Try external keyboard"

    if 'sound' in msg or 'audio' in msg:
        return "No sound?\n\n1. Check volume\n2. Update audio drivers\n3. Check output device"

    if 'overheat' in msg or 'hot' in msg:
        return "Laptop overheating?\n\n1. Clean the vents\n2. Use on hard surface\n3. Check fan is working"

    # Default response
    return "I can help with laptop problems!\n\nTry asking about:\n- Slow laptop\n- WiFi issues\n- Battery problems\n- Display issues\n\nOr enter an error code like:\n- 0x80070005 (Windows)\n- 601 (HP)\n- 2100 (Lenovo)\n- 55 (ASUS)\n- 2000:0142 (Dell)"

# Run the app
if __name__ == '__main__':
    app.run(debug=True)