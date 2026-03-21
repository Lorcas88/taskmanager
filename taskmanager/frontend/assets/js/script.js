function getLabelText(input) {
  const label = document.querySelector(`label[for="${input.id}"]`)
  return label ? label.textContent.trim() : input.name || 'Este campo'
}

function getErrorMessage(input) {
  const fieldName = getLabelText(input)
  const v = input.validity

  if (v.valueMissing) {
    return `El campo "${fieldName}" es obligatorio.`
  }

  if (v.patternMismatch) {
    return `El campo "${fieldName}" no cumple con el formato requerido.`
  }

  if (v.customError) {
    return input.validationMessage
  }

  return `El campo "${fieldName}" no es válido.`
}

// No need to use DOMContentLoaded if the script is at the end of the body
const form = document.querySelector('form')
const message = document.getElementById('message')
if (form) {
  form.addEventListener('submit', (e) => {
    e.preventDefault()
    e.stopPropagation()

    let errors = []
    const inputs = form.querySelectorAll('input')

    const password = document.getElementById('password')
    const confirm = document.getElementById('confirm-password')

    if (password && confirm && password.value !== confirm.value) {
      confirm.setCustomValidity('Las contraseñas no coinciden')
    }

    if (!form.checkValidity()) {
      inputs.forEach((input) => {
        if (!input.checkValidity()) {
          errors.push(getErrorMessage(input))
        }
      })

      message.className = 'alert alert-danger'
      message.innerHTML = errors.join('<br>')
    } else {
      message.className = 'alert alert-success'
      message.innerHTML = 'Formulario enviado'
    }
  })
}
