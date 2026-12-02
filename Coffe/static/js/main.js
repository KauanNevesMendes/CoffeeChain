/**
 * CoffeeChain - Main JavaScript
 * Funcionalidades gerais do sistema
 */

document.addEventListener('DOMContentLoaded', function() {
    // Inicializar tooltips do Bootstrap
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Desabilitar formulário após envio para evitar dupla submissão
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Enviando...';
            }
        });
    });

    // Confirmar antes de excluir
    const deleteLinks = document.querySelectorAll('a[href*="delete"]');
    deleteLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            // Se já está em página de confirmação, não mostrar alerta novamente
            if (!document.querySelector('.card-header.bg-danger')) {
                if (!confirm('Tem certeza que deseja excluir este item?')) {
                    e.preventDefault();
                }
            }
        });
    });

    // Auto-fechar alertas após 5 segundos
    const alerts = document.querySelectorAll('.alert:not(.alert-danger)');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Formatar inputs de moeda
    const currencyInputs = document.querySelectorAll('input[name*="price"], input[name*="cost"]');
    currencyInputs.forEach(input => {
        input.addEventListener('blur', function() {
            formatCurrency(this);
        });
    });

    // Animação de entrada dos elementos
    const elements = document.querySelectorAll('.card, .stat-card, .page-header');
    elements.forEach((el, index) => {
        el.style.animation = `slideUp 0.5s ease ${index * 0.1}s backwards`;
    });
});

/**
 * Formata valor como moeda brasileira
 */
function formatCurrency(input) {
    let value = input.value.replace(/\D/g, '');
    value = (value / 100).toFixed(2);
    value = value.replace('.', ',');
    input.value = value;
}
