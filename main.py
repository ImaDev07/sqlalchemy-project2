from crud import get_products

def work_with_db():
    print('Добро пожаловать в базу товаров')

    while True:
        print('\nВыберите действие:')
        print('1. Показать все товары')
        print('2. Купить товар')
        print('q. Выход')

        choice = input('Ваш выбор: ')

        if choice == '1':
            for id, name, price, quantity in get_products():
                print(f'{id}: {name} - {price}руб. ({quantity} шт.)')

        elif choice == '2':
            for id, name, price, quantity in get_products():
                print(f'{id}: {name} - {price}руб. ({quantity} шт.)')

            product_id = int(input('\nВведите ID товара: '))
            qty = int(input('Сколько штук: '))

            products = get_products()
            for id, name, price, quantity in products:
                if id == product_id:
                    total = price * qty
                    print(f'\nВы выбрали: {name} — {qty} шт.')
                    print(f'Итого: {total}руб.')

        elif choice == 'q':
            break

work_with_db()
