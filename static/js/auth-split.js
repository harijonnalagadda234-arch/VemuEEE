document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll("[data-auth-shell]").forEach((shell) => {
        const loginPane = shell.querySelector("[data-login-pane]");
        const registerPane = shell.querySelector("[data-register-pane]");
        if (!loginPane) {
            return;
        }

        const setMode = (mode) => {
            const registering = mode === "register" && Boolean(registerPane);
            shell.classList.toggle("is-registering", registering);
            loginPane.setAttribute("aria-hidden", String(registering));
            loginPane.toggleAttribute("inert", registering);
            if (registerPane) {
                registerPane.setAttribute("aria-hidden", String(!registering));
                registerPane.toggleAttribute("inert", !registering);
            }
        };

        setMode(shell.dataset.startMode);

        shell.addEventListener("click", (event) => {
            const target = event.target instanceof Element ? event.target : null;
            if (!target) {
                return;
            }

            const passwordToggle = target.closest("[data-password-toggle]");
            if (passwordToggle && shell.contains(passwordToggle)) {
                const control = passwordToggle.closest(".auth-password-control");
                const input = control && control.querySelector("input");
                if (!input) {
                    return;
                }

                const reveal = input.type === "password";
                input.type = reveal ? "text" : "password";
                passwordToggle.setAttribute("aria-label", reveal ? "Hide password" : "Show password");
                passwordToggle.setAttribute("aria-pressed", String(reveal));
                return;
            }

            const trigger = target.closest("[data-auth-mode]");
            if (!trigger || !shell.contains(trigger)) {
                return;
            }

            if (trigger.dataset.authMode === "register" && !registerPane) {
                return;
            }

            event.preventDefault();
            setMode(trigger.dataset.authMode);
        });

        shell.querySelectorAll("[data-auth-form]").forEach((form) => {
            form.addEventListener("submit", () => {
                const submit = form.querySelector('button[type="submit"]');
                if (submit) {
                    submit.disabled = true;
                }
            });
        });
    });
});
