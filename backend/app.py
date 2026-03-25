from flask import Flask, request, jsonify, send_from_directory
from ibm_watson import AssistantV2
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
import os

app = Flask(__name__)
FRONTEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend'))

@app.route('/')
def home():
    return send_from_directory(FRONTEND_DIR, 'index.html')

@app.route('/<path:filename>')
def serve_frontend_file(filename):
    return send_from_directory(FRONTEND_DIR, filename)

API_KEY = "zTCQUB79ZwGg_OIDYINKvX5iUXSkBWYRIiWiYVq9ZG9B"
URL = "https://api.us-south.assistant.watson.cloud.ibm.com/instances/1f644b0a-f4af-44b9-9591-afe80666b974"
ASSISTANT_ID = "f789f8ac-d0f0-4c8e-ba17-00df79416fb0"
ENVIRONMENT_ID = "c4341cb0-410f-4c40-93ea-8b6e1190c8ea"

authenticator = IAMAuthenticator(API_KEY)
assistant = AssistantV2(
    version='2024-08-25',
    authenticator = authenticator
)

assistant.set_service_url(URL)


session = assistant.create_session(
    assistant_id=ASSISTANT_ID,
    environment_id=ENVIRONMENT_ID
).get_result()

session_id = session['session_id']


@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    return response

@app.route('/chat', methods=['GET', 'POST', 'OPTIONS'])
def chat():
    if request.method == 'OPTIONS':
        return jsonify({"response": "OK"})

    if request.method == 'GET':

        return send_from_directory(FRONTEND_DIR, 'index.html')

    try:
        user_message = request.json.get("message")

        session = assistant.create_session(
            assistant_id=ASSISTANT_ID
        ).get_result()

        session_id = session['session_id']

        response = assistant.message(
            assistant_id=ASSISTANT_ID,
            session_id=session_id,
            input={
                'message_type': 'text',
                'text': user_message
            }
        ).get_result()

        generic = response.get('output', {}).get('generic', [])

        if generic:
            reply = generic[0].get('text', 'Sem resposta.')
        else:
            reply = "Não entendi sua mensagem."

        return jsonify({"response": reply})

    except Exception as e:
        return jsonify({"response": "Erro ao processar mensagem."})


if __name__ == '__main__':
    app.run(debug=True)