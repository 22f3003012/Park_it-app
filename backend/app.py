from flask import Flask
from flask_security import Security

from flask_restful import Api

from flask_cors import CORS

from controllers.database import db
from controllers.config import Config
from controllers.user_datastore import user_datastore

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    security = Security(app, user_datastore)

    api = Api(app, prefix='/api')

    with app.app_context():
        db.create_all()

        admin_role = user_datastore.find_or_create_role(name='admin', description='Administrator')
        user_role = user_datastore.find_or_create_role(name='user', description='Regular User')

        if not user_datastore.find_user(email='admin@gmail.com'):
            user_datastore.create_user(
                email = "admin@gmail.com",
                password = "admin123",
                roles=[admin_role]
            )
        
        db.session.commit()

    return app, api


app, api = create_app()
CORS(app, origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ])


@app.route('/celery_example', methods=['GET'])
def celery_example():
    from celery_app import example_task
    example_task.delay()
    return {
        'message': 'Celery task has been started!'
    }, 200

@app.route('/generate_csv', methods=['GET'])
def generate_csv():
    from celery_app import generate_csv
    generate_csv.delay()
    return {
        'message': 'CSV generation task has been started!'
    }, 200


from controllers.authentication_apis import LoginAPI, LogoutAPI, RegisterAPI, CheckEmailAPI
api.add_resource(LoginAPI, '/login')
api.add_resource(LogoutAPI, '/logout')
api.add_resource(RegisterAPI, '/register')
api.add_resource(CheckEmailAPI, '/check-email')

from controllers.crud_apis import CategoryCrudAPI
api.add_resource(CategoryCrudAPI, '/categories', '/categories/<int:category_id>')

if __name__ == "__main__":
    app.run(debug=True)