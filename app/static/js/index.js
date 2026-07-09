document.addEventListener("DOMContentLoaded", () => {

    // =========================
    // PROFILE VIEW MODAL
    // =========================

    const modalProfile = document.getElementById("modal-profile");
    const modalProfileClose = document.getElementById("modal-profile-close");
    const topAvatar = document.querySelector(".top-avatar");

    topAvatar.addEventListener("click", () => {
        modalProfile.classList.add("active");
    });

    modalProfileClose.addEventListener("click", () => {
        modalProfile.classList.remove("active");
    });


    // =========================
    // PROFILE EDIT MODAL
    // =========================

    const modalProfileEdit = document.getElementById("modal-profile-edit");
    const modalEditClose = document.getElementById("modal-edit-close");
    const openEditModal = document.getElementById("open-edit-modal");

    openEditModal.addEventListener("click", () => {
        modalProfile.classList.remove("active");
        modalProfileEdit.classList.add("active");
    });

    modalEditClose.addEventListener("click", () => {
        modalProfileEdit.classList.remove("active");
    });


    // =========================
    // CHANGE PASSWORD MODAL
    // =========================

    const modalChangePassword = document.getElementById("modal-change-password");
    const openChangePassword = document.getElementById("open-change-password");
    const cancelChangePassword = document.getElementById("cancel-change-password");

    openChangePassword.addEventListener("click", () => {
        modalProfileEdit.classList.remove("active");
        modalChangePassword.classList.add("active");
    });

    cancelChangePassword.addEventListener("click", () => {
        modalChangePassword.classList.remove("active");
        modalProfileEdit.classList.add("active");
    });


    // =========================
    // DELETE PROFILE MODAL
    // =========================

    const modalConfirmDelete = document.getElementById("modal-confirm-delete");
    const openDeleteProfile = document.getElementById("open-delete-profile");
    const cancelDeleteBtn = document.getElementById("cancel-delete-btn");
    const confirmDeleteBtn = document.getElementById("confirm-delete-btn");

    openDeleteProfile.addEventListener("click", () => {
        modalProfileEdit.classList.remove("active");
        modalConfirmDelete.classList.add("active");
    });

    cancelDeleteBtn.addEventListener("click", () => {
        modalConfirmDelete.classList.remove("active");
        modalProfileEdit.classList.add("active");
    });

    confirmDeleteBtn.addEventListener("click", () => {
        fetch(DELETE_PROFILE_URL, {
            method: "POST"
        })
        .then(res => {
            if (res.redirected) {
                window.location.href = res.url;
            }
        });
    });


    // =========================
    // EDIT TASK MODAL (OLD SYSTEM)
    // =========================

    const editButtons = document.querySelectorAll('.edit-btn');
    const modalEditTask = document.getElementById('modal-edit');
    const modalEditTaskClose = document.querySelector('#modal-edit .close-btn, #modal-edit-close');
    const editForm = document.getElementById('edit-form');
    const editText = document.getElementById('edit-text');

    editButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const id = btn.dataset.id;
            const text = btn.dataset.text;

            editText.value = text;
            editForm.action = `/edit/${id}`;

            modalEditTask.classList.add('active');
        });
    });

    modalEditTaskClose.addEventListener('click', () => {
        modalEditTask.classList.remove('active');
    });


    // =========================
    // REGISTER VALIDATION
    // =========================

    const registerForm = document.querySelector("#register-form");
    if (registerForm) {
        const emailInput = document.querySelector("input[name='email']");
        const passwordInput = document.querySelector("input[name='password']");
        const confirmInput = document.querySelector("input[name='confirm_password']");

        const emailRegex = /^[\w.-]+@[\w.-]+\.\w+$/;
        const phoneRegex = /^\+?\d{10,15}$/;

        registerForm.addEventListener("submit", (e) => {
            const email = emailInput.value.trim();
            const password = passwordInput.value.trim();
            const confirm = confirmInput.value.trim();

            if (!(emailRegex.test(email) || phoneRegex.test(email))) {
                alert("Email або телефон введено неправильно");
                e.preventDefault();
                return;
            }

            if (password.length < 8) {
                alert("Пароль має бути мінімум 8 символів");
                e.preventDefault();
                return;
            }

            if (password !== confirm) {
                alert("Паролі не співпадають");
                e.preventDefault();
                return;
            }
        });
    }


    // =========================
    // CHANGE PASSWORD VALIDATION
    // =========================

    const passwordForm = document.querySelector("#password-form");
    if (passwordForm) {
        const old_passwordInput = document.querySelector("input[name='old_password']");
        const new_passwordInput = document.querySelector("input[name='new_password']");
        const confirm_newInput = document.querySelector("input[name='confirm_new']");

        passwordForm.addEventListener("submit", (e) => {
            const password = new_passwordInput.value.trim();
            const confirm = confirm_newInput.value.trim();

            if (password.length < 8) {
                alert("Password must be at least 8 characters");
                e.preventDefault();
                return;
            }

            if (password !== confirm) {
                alert("Passwords do not match");
                e.preventDefault();
                return;
            }
        });
    }

    // =========================
    // PASSWORD VISIBILITY TOGGLE
    // =========================

    document.querySelectorAll('.toggle-eye').forEach(eye => {
        eye.addEventListener('click', () => {
            const input = eye.previousElementSibling;
            input.type = input.type === "password" ? "text" : "password";
        });
    });


});
