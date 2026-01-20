import requests


class VK:
    def __init__(self, access_token, user_id, version='5.131'):
        self.token = access_token
        self.id = user_id
        self.version = version
        self.params = {'access_token': self.token, 'v': self.version}

    def users_info(self):
        url = 'https://api.vk.com/method/users.get'
        params = {'user_ids': self.id}
        response = requests.get(url, params={**self.params, **params})
        return response.json()

    def get_chat(self):
        url = 'https://api.vk.com/method/messages.getChat'
        # params = {'user_ids': self.id}
        response = requests.get(url, params={**self.params})
        return response.json()


access_token = input('Введите токен: ')
user_id = input('Введите ID: ')
vk = VK(access_token, user_id)

# Метод ниже не срабатывает, при всех доступных мне токенах
print(vk.get_chat())
# В вопросах к заданию писали использовать сервисный токен, он генерирует ошибку
# "Application authorization failed: method is unavailable with service token."

# Пытался самостоятельно получить с помощью ключа группы, ошибка ниже
# "Group authorization failed: method is unavailable with group auth."

# я реально не понимаю что мне делать, в ВК бизнес регистрироваться?
# в чате вопросах по заданию только говорят что "Команда уже в курсе, и решается вопрос с курсовой."
# И что "Вам необходимо сдать работу на проверку (в начатом виде) и уточнить у дипломного руководителя, как решить данную проблему."
