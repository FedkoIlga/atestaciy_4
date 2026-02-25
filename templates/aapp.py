
# Импорт необходимых модулей из библиотек Flask и Flask-WTF
from flask import Flask, render_template
from flask_wtf import FlaskForm

# Импорт классов полей из модуля wtforms
from wtforms import StringField, IntegerField, SubmitField, TelField, RadioField, DateField

# Импорт валидаторов из модуля wtforms.validators
from wtforms.validators import InputRequired

# Импорт модуля SQLAlchemy
from flask_sqlalchemy import SQLAlchemy

# Создаем экземпляр Flask с названием приложения
app = Flask(__name__)

# Установка URI для подключения к базе данных
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///new.db'

# Создаем объект базы данных
db = SQLAlchemy(app)

# Класс Путешествий для базы данных
class Tur(db.Model):
    #Указываем им таблицы
    __tablename__ = 'new'

    # Заводим поля
    id = db.Column(db.Integer, primary_key=True)
    place = db.Column(db.String(80))
    datas = db.Column(db.String(80))
    money = db.Column(db.Integer)
    usluga1 = db.Column(db.String(120))
    usluga2 = db.Column(db.String(120))
    name = db.Column(db.String(120))



    # Инициализатор для создания объектов класса
    def __init__(self,id,place,datas,money,usluga1,usluga2,name):
        self.id = id
        self.place = place
        self.datas= datas
        self.money = money
        self.usluga1 = usluga1
        self.usluga2 = usluga2
        self.name = name
        


# Определение класса формы регистрации
class RegistrationForm(FlaskForm):  
    # Заводим поля
    id = IntegerField()
    place = StringField(validators=[InputRequired()])
    datas = DateField(validators=[InputRequired()], format='%Y-%m-%d')
    money = IntegerField(validators=[InputRequired()])
    usluga1 = StringField(validators=[InputRequired()])
    usluga2 = StringField(validators=[InputRequired()]) 
    name = StringField(validators=[InputRequired()])
   # Поле кнопки отправки формы
    submit = SubmitField(label=('Submit'))


# Обработчик маршрута для главной страницы
@app.route('/')
def index():
    return render_template('main.html')

# Обработчик маршрута для страницы путешествий с таблицей
@app.route('/travels')
def travel():
    #SELECT запрос на получение всей таблицы (список записей)
    travels = Tur.query.all() 
    # Вывод полученных Путешествий в консоль
    for travel in travels:
        print(travel)
    # Возвращаем html c таблицей
    return render_template('travels.html', travels = travels)

# Обработчик маршрута для страницы бронирования
@app.route('/booking', methods=['GET', 'POST'])
def booking():
    # Создаем экземпляр формы для бронирования
    form = RegistrationForm()

    # Проверяем, была ли форма отправлена и прошла ли валидацию
    if form.validate_on_submit():
        # Если форма прошла валидацию, получаем данные из полей формы
        id, place, datas, money, usluga1, usluga2, name= form.id.data, form.place.data, form.datas.data, form.money.data, form.usluga1.data, form.usluga2.data, form.name.data   
        # Выводим данные формы в консоль для отладки
        print(place, datas, money, usluga1, usluga2,name,id)
        # Создаем новый объект Путешествие
        new_travel = Tur(place=place, datas=datas,money=money,usluga1=usluga1, usluga2=usluga2, name=name,id=id)
        db.session.add(new_travel)  # Добавляем Путешествие в базу данных
        db.session.commit()  # Фиксация изменений в базе данных
        # Возвращаем приветственное сообщение (html) с использованием имени пользователя
        return render_template('success_reg.html', name=name)
    
    # Если форма не была отправлена или не прошла валидацию,
    # отображаем HTML-шаблон с формой регистрации,
    # передавая объект формы для отображения введенных пользователем данных
    return render_template('reg_form_wtf.html', form=form)


if __name__ == '__main__':
    app.config["WTF_CSRF_ENABLED"] = False  # Отключаем проверку CSRF для WTForms
    app.run(debug=True)  # Запускаем приложение в режиме отладки