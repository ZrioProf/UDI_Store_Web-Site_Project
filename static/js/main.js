// Небольшие интерактивные функции для UDI Store.

document.addEventListener("DOMContentLoaded", function () {
    console.log("UDI Store loaded");

    // Автоматически скрываем flash-сообщения через несколько секунд.
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function (alert) {
        setTimeout(function () {
            const bootstrapAlert = bootstrap.Alert.getOrCreateInstance(alert);
            bootstrapAlert.close();
        }, 4500);
    });
});
