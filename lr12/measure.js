const { chromium } = require('playwright-core');
const V = [
 [28,16,16,4,12,'Бібліотека','Казки|Тиждень прокату · 45 ₴','Детектив|Два тижні прокату · 55 ₴','Атлас|Місяць прокату · 65 ₴',72,240],
 [24,20,12,8,8,'Спортклуб','Теніс|Година за столом · 45 ₴','Тренажери|Разовий візит · 55 ₴','Йога|Заняття в групі · 65 ₴',68,220],
 [26,24,20,6,16,'Веломайстерня','Шини|Перевірка тиску · 45 ₴','Гальма|Регулювання · 55 ₴','Ланцюг|Чищення та змащення · 65 ₴',82,278],
 [30,12,16,4,20,'Кінотеатр','Мультфільм|Ранковий сеанс · 45 ₴','Комедія|Денний сеанс · 55 ₴','Пригоди|Вечірній сеанс · 65 ₴',72,256],
 [32,8,12,8,12,'Копіцентр','Друк|Десять сторінок · 45 ₴','Палітурка|Пластикова пружина · 55 ₴','Фото|Чотири знімки на документи · 65 ₴',68,228],
 [28,16,20,6,8,'Зоомагазин','Корм|Для акваріумних риб · 45 ₴',"М'ячик|Іграшка для кота · 55 ₴",'Повідець|Для малого собаки · 65 ₴',82,262],
 [24,20,16,4,16,'ІТ-сервіс','Програма|Встановлення · 45 ₴','Чищення|Клавіатура й корпус · 55 ₴','Діагностика|Пошук несправності · 65 ₴',72,248],
 [26,24,12,8,20,'Музей','Радіо|Виставка приймачів · 45 ₴',"Комп'ютери|Зала обчислювальної техніки · 55 ₴",'Екскурсія|Маршрут із гідом · 65 ₴',68,244],
 [30,12,20,6,12,'Прокат','Ліхтар|Одна доба · 45 ₴','Килимок|Одна доба · 55 ₴','Намет|Одна доба · 65 ₴',82,270],
 [32,8,16,4,8,'Рослини','Кактус|Горщик 7 см · 45 ₴','Фіалка|Горщик 9 см · 55 ₴','Алое|Горщик 12 см · 65 ₴',72,232],
];
const css = v => '*{box-sizing:border-box;margin:0;padding:0}body{font-family:Inter,"Segoe UI",Arial,sans-serif;font-size:16px}.screen{max-width:390px;min-height:100vh;margin:0 auto;padding:60px 16px 40px}.title{font-size:'+v[0]+'px;line-height:34px;margin-bottom:26px}.list{display:flex;flex-direction:column;gap:'+v[4]+'px;list-style:none}.card{display:flex;flex-direction:column;gap:'+v[3]+'px;padding:'+v[2]+'px;border-radius:'+v[1]+'px}.card__name{font-size:16px;font-weight:600;line-height:19px}.card__note{font-size:14px;line-height:17px}';
(async () => {
  const b = await chromium.launch({ channel: 'chrome' });
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, isMobile: true });
  let n = 0;
  for (const v of V) {
    n++;
    const li = v.slice(6, 9).map(s => { const [a, c] = s.split('|'); return '<li class="card"><h2 class="card__name"><a href="#">' + a + '</a></h2><p class="card__note">' + c + '</p></li>'; }).join('');
    await p.setContent('<!doctype html><meta name="viewport" content="width=device-width, initial-scale=1"><style>' + css(v) + '</style><main class="screen"><h1 class="title">' + v[5] + '</h1><ul class="list">' + li + '</ul></main>');
    const r = await p.evaluate(() => { const box = e => e.getBoundingClientRect(); return { cards: [...document.querySelectorAll('.card')].map(e => box(e).width + 'x' + box(e).height), list: box(document.querySelector('.list')).height, title: box(document.querySelector('.title')).height, scroll: document.documentElement.scrollWidth }; });
    console.log('v' + n + ' cards ' + r.cards.join(' ') + ' list ' + r.list + ' title ' + r.title + ' (table ' + v[9] + '/' + v[10] + ') scrollWidth ' + r.scroll);
  }
  await b.close();
})();
