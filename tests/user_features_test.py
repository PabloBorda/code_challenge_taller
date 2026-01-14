from repositories.users import UsersRepository
from model.user import User


class UserFeaturesTest():


    def setUp(self):
        self.users_repo = UsersRepository()


    def test_user_creation(self):
        u = self.users_repo.create_user('TestUser', 'testemail@email.com')
        assert u.username == 'TestUser'
        assert u.email == 'testemail@email.com'


    def add_users_to_repo(self, user_id, feature_name, feature_value):
        u0 = UsersRepository.create_user('User One','useremail1@email.com')
        u1 = UsersRepository.create_user('User One','useremail1@email.com')
        u2 = UsersRepository.create_user('User two','useremail2@email.com')
        u3 = UsersRepository.create_user('User three','useremail3@email.com')
        assert UsersRepository.usercount() == 4   

    def test_user_email_update(self):
        u = self.users_repo.create_user('TestUser', 'changed_email@email.com')
        assert u.email == 'changed_email@email.com'