const deleteButton = document.querySelectorAll('table td button[data-url]')
const modal = document.getElementById('modal-delete')

deleteButton.forEach((button) => {
  button.addEventListener('click', () => {
    const formDelete = modal.querySelector('form')
    if (formDelete) {
      formDelete.setAttribute('action', button.dataset.url)
    }
  })
})
