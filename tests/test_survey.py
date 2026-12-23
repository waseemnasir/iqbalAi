"""Survey answers must survive a restart."""
from app.models.models import SurveyModel, UserModel
from app.utils.db import init_db


def test_survey_answers_survive_a_restart(app):
    with app.app_context():
        user = UserModel.create_user('sara', 'sara@example.com', 'secret-pass', '9', 'English', 'groq-key')
        SurveyModel(user).save_survey_response(9, 'Great tutor')
        init_db(app)  # runs every time the app starts
        assert SurveyModel(user).has_submitted_survey()
