(function () {
  var $ = function (id) {
    return document.getElementById(id);
  };

  // Каталог страв Smash & Grill
  var MENU_ITEMS = [
    {
      id: 1,
      title: 'Класик Смеш Бургер',
      category: 'burgers',
      price: 215,
      weight: '270 г',
      spicy: false,
      emoji: '🍔',
      badge: 'Хіт',
      desc: 'Соковита котлета з мармурової яловичини, подвійний сир Чеддер, мариновані огірки, карамелізована цибуля та фірмовий соус у булочці Бріош.'
    },
    {
      id: 2,
      title: 'Діабло Халапеньйо Смеш',
      category: 'burgers',
      price: 245,
      weight: '295 г',
      spicy: true,
      emoji: '🌶️',
      badge: 'Гострий',
      desc: 'Яловича смеш-котлета, сир Чеддер, багато перцю Халапеньйо, хрусткий бекон, томати та вогняний соус Шрірача-айолі.'
    },
    {
      id: 3,
      title: 'Техас BBQ Бекон Бургер',
      category: 'burgers',
      price: 265,
      weight: '310 г',
      spicy: false,
      emoji: '🥓',
      badge: 'Крафт',
      desc: 'Подвійна порція смаженого бекону, яловичина на грилі, кільця хрусткої цибулі фрі, Чеддер та димний соус BBQ.'
    },
    {
      id: 4,
      title: 'Кріспі Чікен Трюфель',
      category: 'burgers',
      price: 205,
      weight: '260 г',
      spicy: false,
      emoji: '🍗',
      badge: 'Ніжний',
      desc: 'Хрустке куряче філе у кукурудзяній паніровці, салат Айсберг, свіжі томати, пармезан і трюфельний соус.'
    },
    {
      id: 5,
      title: 'Дабл Чіз Смеш Комбо',
      category: 'combos',
      price: 345,
      weight: '680 г',
      spicy: false,
      emoji: '🍱',
      badge: 'Вигідно -15%',
      desc: 'Подвійний чізбургер (2 котлети), велика порція картоплі фрі з трюфельним соусом та банка крафтової коли 0.33 л.'
    },
    {
      id: 6,
      title: 'Хот Вінгз & Бургер Комбо',
      category: 'combos',
      price: 375,
      weight: '720 г',
      spicy: true,
      emoji: '🔥',
      badge: 'Гостре комбо',
      desc: 'Діабло Халапеньйо Бургер, 5 гострих курячих крилець у глазурі Баффало, картопляні діпи та напій.'
    },
    {
      id: 7,
      title: 'Батат Фрі з пармезаном',
      category: 'snacks',
      price: 125,
      weight: '190 г',
      spicy: false,
      emoji: '🍟',
      badge: 'Снек',
      desc: 'Хрусткий солодкий батат фрі, посипаний тертим витриманим пармезаном. Подається з трюфельним соусом.'
    },
    {
      id: 8,
      title: 'Крафтовий Лимонад Манго-Чилі',
      category: 'drinks',
      price: 85,
      weight: '400 мл',
      spicy: true,
      emoji: '🥤',
      badge: 'Власне виробництво',
      desc: 'Освіжаючий натуральний лимонад на основі пюре стиглого манго, соку лайма та легкої пікантної нотки чилі.'
    }
  ];

  // Демо-замовлення для трекінгу (поки бекенд ще не підключений)
  var DEMO_ORDERS = {
    '101': {
      status: 'Готується на грилі 🔥',
      details: 'Клієнт: Олександр • Дабл Чіз Смеш Комбо (1 шт.) • Орієнтовний час доставки: 25 хв.'
    },
    '102': {
      status: 'Кур’єр вже в дорозі 🛵',
      details: 'Клієнт: Марія • Техас BBQ Бекон Бургер (2 шт.) • Кур’єр прибуде через 10 хв.'
    },
    '103': {
      status: 'Доставлено ✅',
      details: 'Клієнт: Ігор • Класик Смеш Бургер + Батат Фрі • Замовлення успішно вручено.'
    }
  };

  var FREE_DELIVERY_THRESHOLD = 600;
  var STANDARD_DELIVERY_FEE = 80;

  var currentCategory = 'all';
  var cart = [];
  var activePromo = null; // 'BURGER20' | 'FREEDEL' | null

  // --- ТЕМА (LIGHT / DARK) ---
  var root = document.documentElement;
  var savedTheme = localStorage.getItem('sg_theme');
  if (savedTheme) {
    root.setAttribute('data-theme', savedTheme);
  }

  $('themeToggle').addEventListener('click', function () {
    var isDark =
      root.getAttribute('data-theme') === 'dark' ||
      (!root.getAttribute('data-theme') &&
        window.matchMedia('(prefers-color-scheme: dark)').matches);
    var nextTheme = isDark ? 'light' : 'dark';
    root.setAttribute('data-theme', nextTheme);
    localStorage.setItem('sg_theme', nextTheme);
  });

  // --- МОБІЛЬНЕ МЕНЮ ---
  var nav = $('mainNav');
  var menuToggle = $('menuToggle');
  menuToggle.addEventListener('click', function () {
    var isOpen = nav.classList.toggle('open');
    menuToggle.setAttribute('aria-expanded', String(isOpen));
  });

  // --- МОДУЛЬ 1: РЕНДЕР ТА ФІЛЬТРАЦІЯ МЕНЮ ---
  function renderMenu() {
    var query = $('searchInput').value.trim().toLowerCase();
    var spicyOnly = $('spicyOnly').checked;
    var sortBy = $('sortSelect').value;

    var filtered = MENU_ITEMS.filter(function (item) {
      var matchCat = currentCategory === 'all' || item.category === currentCategory;
      var matchQuery =
        !query ||
        item.title.toLowerCase().indexOf(query) !== -1 ||
        item.desc.toLowerCase().indexOf(query) !== -1;
      var matchSpicy = !spicyOnly || item.spicy;
      return matchCat && matchQuery && matchSpicy;
    });

    if (sortBy === 'asc') {
      filtered.sort(function (a, b) { return a.price - b.price; });
    } else if (sortBy === 'desc') {
      filtered.sort(function (a, b) { return b.price - a.price; });
    }

    var grid = $('menuGrid');
    grid.innerHTML = '';

    if (filtered.length === 0) {
      $('emptyMenuMsg').classList.remove('hidden');
      return;
    }
    $('emptyMenuMsg').classList.add('hidden');

    filtered.forEach(function (item) {
      var card = document.createElement('article');
      card.className = 'menu-card';
      card.setAttribute('data-cat', item.category);
      card.setAttribute('data-id', String(item.id));

      card.innerHTML =
        '<div class="menu-pic">' +
          '<div class="card-badges">' +
            '<span class="tag-badge">' + item.badge + '</span>' +
            (item.spicy ? '<span class="tag-badge tag-spicy">🌶️ Гостре</span>' : '') +
          '</div>' +
          '<span aria-hidden="true">' + item.emoji + '</span>' +
        '</div>' +
        '<div class="menu-body">' +
          '<div class="menu-meta">' + item.weight + '</div>' +
          '<h3>' + item.title + '</h3>' +
          '<p>' + item.desc + '</p>' +
          '<div class="menu-foot">' +
            '<span class="menu-price">' + item.price + ' ₴</span>' +
            '<div class="card-actions">' +
              '<button class="icon-btn info-btn" type="button" data-id="' + item.id + '" title="Детальніше">ℹ️</button>' +
              '<button class="btn sm add-to-cart" type="button" data-id="' + item.id + '">В кошик +</button>' +
            '</div>' +
          '</div>' +
        '</div>';

      grid.appendChild(card);
    });

    // Обробники кнопок "В кошик +" та "Детальніше"
    grid.querySelectorAll('.add-to-cart').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var id = +btn.getAttribute('data-id');
        var found = MENU_ITEMS.find(function (i) { return i.id === id; });
        if (found) addToCart(found.id, found.title, found.price, found.weight);
      });
    });

    grid.querySelectorAll('.info-btn').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var id = +btn.getAttribute('data-id');
        var found = MENU_ITEMS.find(function (i) { return i.id === id; });
        if (found) openItemModal(found);
      });
    });
  }

  document.querySelectorAll('.filter-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      document.querySelectorAll('.filter-btn').forEach(function (b) {
        b.classList.remove('active');
      });
      btn.classList.add('active');
      currentCategory = btn.getAttribute('data-filter');
      renderMenu();
    });
  });

  ['searchInput', 'spicyOnly', 'sortSelect'].forEach(function (id) {
    $(id).addEventListener('input', renderMenu);
    $(id).addEventListener('change', renderMenu);
  });

  $('addHeroCombo').addEventListener('click', function () {
    var combo = MENU_ITEMS.find(function (i) { return i.id === 5; });
    if (combo) {
      addToCart(combo.id, combo.title, combo.price, combo.weight);
      location.hash = 'checkout';
    }
  });

  // Модальне вікно страви
  var modal = $('itemModal');
  function openItemModal(item) {
    $('modalTitle').textContent = item.title;
    $('modalMeta').textContent = item.weight + ' • ' + item.price + ' ₴';
    $('modalDesc').textContent = item.desc;
    $('modalAddBtn').onclick = function () {
      addToCart(item.id, item.title, item.price, item.weight);
      modal.close();
    };
    if (typeof modal.showModal === 'function') {
      modal.showModal();
    }
  }

  $('closeModal').addEventListener('click', function () {
    modal.close();
  });

  // --- МОДУЛЬ 2: КОНСТРУКТОР БУРГЕРА ---
  var customBurgerState = { title: '', price: 185, weight: '260 г' };

  function updateBuilder() {
    var bunOpt = $('bunSelect').options[$('bunSelect').selectedIndex];
    var pattyOpt = $('pattySelect').options[$('pattySelect').selectedIndex];
    var sauceOpt = $('sauceSelect').options[$('sauceSelect').selectedIndex];

    var price = +bunOpt.value + +pattyOpt.value + +sauceOpt.value;
    var weight = +bunOpt.getAttribute('data-weight') + +pattyOpt.getAttribute('data-weight') + 40;
    var kcal = +bunOpt.getAttribute('data-kcal') + +pattyOpt.getAttribute('data-kcal') + 60;

    var parts = [
      bunOpt.getAttribute('data-name'),
      pattyOpt.getAttribute('data-name')
    ];

    document.querySelectorAll('.topping-cb').forEach(function (cb) {
      if (cb.checked) {
        price += +cb.value;
        weight += +cb.getAttribute('data-weight');
        kcal += +cb.getAttribute('data-kcal');
        parts.push(cb.getAttribute('data-name'));
      }
    });

    parts.push(sauceOpt.getAttribute('data-name'));

    $('customDesc').textContent = parts.join(', ');
    $('customWeight').textContent = weight + ' г';
    $('customKcal').textContent = kcal + ' ккал';
    $('customPrice').textContent = price + ' ₴';

    customBurgerState = {
      title: 'Крафт-бургер (' + pattyOpt.getAttribute('data-name') + ')',
      price: price,
      weight: weight + ' г'
    };
  }

  ['bunSelect', 'pattySelect', 'sauceSelect'].forEach(function (id) {
    $(id).addEventListener('change', updateBuilder);
  });
  document.querySelectorAll('.topping-cb').forEach(function (cb) {
    cb.addEventListener('change', updateBuilder);
  });

  $('addCustomBurger').addEventListener('click', function () {
    updateBuilder();
    addToCart('custom_' + Date.now(), customBurgerState.title, customBurgerState.price, customBurgerState.weight);
  });

  // --- МОДУЛЬ 4: КОШИК, ПРОМОКОД ТА ДОСТАВКА ---
  function addToCart(id, title, price, weight) {
    var existing = cart.find(function (item) {
      return item.id === id && item.title === title && item.price === price;
    });
    if (existing) {
      existing.qty += 1;
    } else {
      cart.push({ id: id, title: title, price: price, weight: weight, qty: 1 });
    }
    $('eCart').textContent = '';
    renderCart();
  }

  function changeQty(index, delta) {
    cart[index].qty += delta;
    if (cart[index].qty <= 0) {
      cart.splice(index, 1);
    }
    renderCart();
  }

  function calculateTotals() {
    var subtotal = 0;
    var totalCount = 0;
    cart.forEach(function (item) {
      subtotal += item.price * item.qty;
      totalCount += item.qty;
    });

    var discount = 0;
    if (activePromo === 'BURGER20') {
      discount = Math.round(subtotal * 0.2);
    }

    var afterDiscount = subtotal - discount;
    var isPickup = $('deliveryType').value === 'pickup';
    var delivery = 0;

    if (subtotal > 0 && !isPickup && activePromo !== 'FREEDEL') {
      delivery = afterDiscount >= FREE_DELIVERY_THRESHOLD ? 0 : STANDARD_DELIVERY_FEE;
    }

    var finalTotal = afterDiscount + delivery;

    return {
      totalCount: totalCount,
      subtotal: subtotal,
      discount: discount,
      afterDiscount: afterDiscount,
      delivery: delivery,
      finalTotal: finalTotal
    };
  }

  function renderCart() {
    var list = $('cartList');
    var totals = calculateTotals();

    $('cartCount').textContent = String(totals.totalCount);
    $('cartHeaderTotal').textContent = totals.finalTotal + ' ₴';

    // Прогрес безкоштовної доставки
    var pct = Math.min(100, Math.round((totals.afterDiscount / FREE_DELIVERY_THRESHOLD) * 100));
    $('deliveryProgress').style.width = pct + '%';
    if (totals.afterDiscount >= FREE_DELIVERY_THRESHOLD || activePromo === 'FREEDEL') {
      $('deliveryHint').innerHTML = '🎉 <b>Вітаємо! Для вашого замовлення діє БЕЗКОШТОВНА доставка (0 ₴)!</b>';
    } else if (totals.subtotal === 0) {
      $('deliveryHint').innerHTML = 'Безкоштовна доставка для замовлень від <b>600 ₴</b> (стандартна доставка — 80 ₴).';
    } else {
      var diff = FREE_DELIVERY_THRESHOLD - totals.afterDiscount;
      $('deliveryHint').innerHTML =
        'Додайте страв ще на <b>' + diff + ' ₴</b> для безкоштовної доставки (зараз доставка 80 ₴).';
    }

    if (cart.length === 0) {
      list.innerHTML = '<p class="cart-empty">Ваш кошик поки порожній. Додайте бургери з меню або конструктора!</p>';
    } else {
      list.innerHTML = '';
      cart.forEach(function (item, idx) {
        var row = document.createElement('div');
        row.className = 'cart-item';
        row.innerHTML =
          '<div>' +
            '<div class="cart-item-title">' + item.title + '</div>' +
            '<div class="cart-item-sub">' + item.price + ' ₴ × ' + item.qty + ' = ' + (item.price * item.qty) + ' ₴</div>' +
          '</div>' +
          '<div class="qty-controls">' +
            '<button type="button" class="qty-btn dec-btn" data-idx="' + idx + '" aria-label="Зменшити">−</button>' +
            '<b>' + item.qty + '</b>' +
            '<button type="button" class="qty-btn inc-btn" data-idx="' + idx + '" aria-label="Збільшити">+</button>' +
          '</div>';
        list.appendChild(row);
      });

      list.querySelectorAll('.dec-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
          changeQty(+btn.getAttribute('data-idx'), -1);
        });
      });
      list.querySelectorAll('.inc-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
          changeQty(+btn.getAttribute('data-idx'), 1);
        });
      });
    }

    $('subtotalPrice').textContent = totals.subtotal + ' ₴';
    $('discountPrice').textContent = (totals.discount > 0 ? '−' + totals.discount : '0') + ' ₴';
    $('deliveryPrice').textContent = totals.delivery + ' ₴';
    $('finalTotalPrice').textContent = totals.finalTotal + ' ₴';
  }

  // Промокоди
  $('applyPromoBtn').addEventListener('click', function () {
    var code = $('promoInput').value.trim().toUpperCase();
    var msg = $('promoMsg');
    msg.className = 'promo-msg';

    if (code === 'BURGER20') {
      activePromo = 'BURGER20';
      msg.textContent = 'Промокод BURGER20 застосовано! Знижка -20% на все меню.';
      msg.classList.add('ok-txt');
    } else if (code === 'FREEDEL') {
      activePromo = 'FREEDEL';
      msg.textContent = 'Промокод FREEDEL застосовано! Безкоштовна доставка.';
      msg.classList.add('ok-txt');
    } else {
      activePromo = null;
      msg.textContent = 'Промокод не знайдено або термін його дії минув.';
      msg.classList.add('err-txt');
    }
    renderCart();
  });

  var checkoutModal = $('checkoutModal');
  var PAYMENT_LABELS = {
    card: 'Карткою кур’єру / Apple Pay',
    online: 'Карткою онлайн (Visa / Mastercard)',
    cash: 'Готівкою при отриманні'
  };

  function updateCheckoutModalSummary() {
    var totals = calculateTotals();
    var count = cart.reduce(function (sum, item) { return sum + item.qty; }, 0);
    $('modalOrderSummary').innerHTML =
      '<span>Позицій у кошику: <b>' + count + '</b></span>' +
      '<span>До сплати: <strong>' + totals.finalTotal + ' ₴</strong></span>';
  }

  $('openCheckoutBtn').addEventListener('click', function () {
    $('eCart').textContent = '';
    $('orderOk').classList.add('hidden');

    if (cart.length === 0) {
      $('eCart').textContent = 'Додайте хоча б одну страву в кошик перед оформленням замовлення.';
      return;
    }

    $('eName').textContent = '';
    $('ePhone').textContent = '';
    $('eAddress').textContent = '';
    updateCheckoutModalSummary();

    if (typeof checkoutModal.showModal === 'function') {
      checkoutModal.showModal();
    }
  });

  $('closeCheckoutModal').addEventListener('click', function () {
    checkoutModal.close();
  });

  checkoutModal.addEventListener('click', function (e) {
    if (e.target === checkoutModal) {
      checkoutModal.close();
    }
  });

  $('deliveryType').addEventListener('change', function () {
    var isPickup = $('deliveryType').value === 'pickup';
    if (isPickup) {
      $('addressGroup').classList.add('hidden');
      $('eAddress').textContent = '';
    } else {
      $('addressGroup').classList.remove('hidden');
    }
    renderCart();
    updateCheckoutModalSummary();
  });

  // Оформлення замовлення
  $('orderForm').addEventListener('submit', function (e) {
    e.preventDefault();
    var name = $('name').value.trim();
    var phone = $('phone').value.trim();
    var deliveryType = $('deliveryType').value;
    var address = $('address').value.trim();
    var paymentEl = document.querySelector('input[name="paymentMethod"]:checked');
    var paymentMethod = paymentEl ? paymentEl.value : 'card';
    var valid = true;

    $('eCart').textContent = '';
    $('eName').textContent = '';
    $('ePhone').textContent = '';
    $('eAddress').textContent = '';
    $('orderOk').classList.add('hidden');

    if (cart.length === 0) {
      $('eCart').textContent = 'Додайте хоча б одну страву в кошик перед оформленням замовлення.';
      checkoutModal.close();
      return;
    }

    if (name.length < 2) {
      $('eName').textContent = 'Вкажіть ваше ім’я (мінімум 2 символи).';
      valid = false;
    }

    var digits = phone.replace(/\D/g, '');
    if (digits.length < 10) {
      $('ePhone').textContent = 'Вкажіть коректний номер телефону (мінімум 10 цифр).';
      valid = false;
    }

    if (deliveryType === 'courier' && address.length < 5) {
      $('eAddress').textContent = 'Вкажіть вулицю та номер будинку для доставки кур’єром.';
      valid = false;
    }

    if (!valid) return;

    var totals = calculateTotals();
    var itemsSummary = cart.map(function (i) { return i.title + ' x' + i.qty; }).join(', ');
    var paymentLabel = PAYMENT_LABELS[paymentMethod] || paymentMethod;

    var payload = {
      name: name,
      phone: phone,
      address: deliveryType === 'pickup' ? 'Самовивіз' : address,
      payment_method: paymentMethod,
      items: itemsSummary,
      total_price: totals.finalTotal,
      promo_code: activePromo || ''
    };

    var okBox = $('orderOk');

    function finishOrder(orderId) {
      DEMO_ORDERS[String(orderId)] = {
        status: 'Прийнято — Готується на грилі 🔥',
        details: 'Клієнт: ' + name + ' • ' + itemsSummary + ' • Оплата: ' + paymentLabel + ' • До сплати: ' + totals.finalTotal + ' ₴'
      };
      okBox.innerHTML =
        '<b>Дякуємо, ' + name + '! Замовлення #' + orderId + ' прийнято!</b><br>' +
        'Оплата: <b>' + paymentLabel + '</b> • Сума до сплати: <b>' + totals.finalTotal + ' ₴</b>.<br>' +
        'Ви можете перевірити статус за номером <code>' + orderId + '</code> у блоці трекінгу.';
      okBox.classList.remove('hidden');
      checkoutModal.close();
      cart = [];
      renderCart();
    }

    if (window.location.protocol.indexOf('http') === 0) {
      fetch('/api/orders', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
        .then(function (res) {
          if (!res.ok) throw new Error('HTTP ' + res.status);
          return res.json();
        })
        .then(function (data) {
          finishOrder(data.id);
        })
        .catch(function () {
          var fallbackId = Math.floor(200 + Math.random() * 800);
          finishOrder(fallbackId);
        });
    } else {
      var localId = Math.floor(200 + Math.random() * 800);
      finishOrder(localId);
    }
  });

  // --- МОДУЛЬ 3: ТРЕКІНГ ЗАМОВЛЕННЯ ---
  $('trackForm').addEventListener('submit', function (e) {
    e.preventDefault();
    var raw = $('trackInput').value.trim().replace(/^#/, '').replace(/^ORD-/i, '');
    $('trackErr').textContent = '';
    $('trackResult').classList.add('hidden');

    if (!raw || !/^\d+$/.test(raw)) {
      $('trackErr').textContent = 'Введіть числовий номер замовлення (наприклад: 101, 102 або 103).';
      return;
    }

    function showTracking(id, status, details) {
      $('trackOrderTitle').textContent = 'Замовлення #' + id;
      $('trackStatusBadge').textContent = status;
      $('trackOrderDetails').textContent = details;
      $('trackResult').classList.remove('hidden');
    }

    if (window.location.protocol.indexOf('http') === 0) {
      fetch('/api/orders/' + raw)
        .then(function (res) {
          if (!res.ok) throw new Error('Not found');
          return res.json();
        })
        .then(function (data) {
          showTracking(
            data.id,
            data.status || 'Готується на грилі 🔥',
            'Клієнт: ' + data.name + ' • ' + data.items + ' • Сума: ' + data.total_price + ' ₴'
          );
        })
        .catch(function () {
          if (DEMO_ORDERS[raw]) {
            showTracking(raw, DEMO_ORDERS[raw].status, DEMO_ORDERS[raw].details);
          } else {
            $('trackErr').textContent = 'Замовлення #' + raw + ' не знайдено. Перевірте номер та спробуйте ще раз.';
          }
        });
    } else if (DEMO_ORDERS[raw]) {
      showTracking(raw, DEMO_ORDERS[raw].status, DEMO_ORDERS[raw].details);
    } else {
      $('trackErr').textContent = 'Замовлення #' + raw + ' не знайдено. Перевірте номер та спробуйте ще раз.';
    }
  });

  // Перший рендер при завантаженні
  renderMenu();
  updateBuilder();
  renderCart();
})();
