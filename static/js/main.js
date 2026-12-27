const burgerButton = document.querySelector('.burger-button');
const navigation = document.querySelector('#main-nav');

burgerButton.addEventListener('click', function () {
    const isOpen = navigation.classList.toggle('open');

    burgerButton.setAttribute('aria-expanded', isOpen);

    burgerButton.setAttribute(
        'aria-label',
        isOpen ? 'Закрыть меню' : 'Открыть меню'
    );

    burgerButton.querySelector('path').setAttribute(
        'd',
        isOpen
            ? 'M6 6l12 12 M18 6L6 18'
            : 'M3 6h18 M3 12h18 M3 18h18'
    );
});