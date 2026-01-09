let currentId = null

const grid = document.getElementById("grid")
const empty = document.getElementById("empty")

const modal = document.getElementById("modal")
const createModal = document.getElementById("createModal")

const modalImg = document.getElementById("modalImg")
const modalTitle = document.getElementById("modalTitle")
const modalLink = document.getElementById("modalLink")

const editBtn = document.getElementById("editBtn")
const addWishBtn = document.getElementById("addWishBtn")
const saveBtn = document.getElementById("saveBtn")

const formTitle = document.getElementById("formTitle")
const formName = document.getElementById("formName")
const formLink = document.getElementById("formLink")
const formImage = document.getElementById("formImage")

document.querySelectorAll(".modal__close, .modal__backdrop").forEach(el => {
  el.onclick = () => {
    modal.classList.remove("is-open")
    createModal.classList.remove("is-open")
  }
})

addWishBtn.onclick = () => {
  currentId = null
  formTitle.textContent = "Новое желание"
  formName.value = ""
  formLink.value = ""
  formImage.value = ""
  createModal.classList.add("is-open")
}

editBtn.onclick = () => {
  formTitle.textContent = "Редактировать"
  createModal.classList.add("is-open")
}

saveBtn.onclick = async () => {
  const fd = new FormData()
  fd.append("title", formName.value)
  if (formLink.value) fd.append("link", formLink.value)
  if (formImage.files[0]) fd.append("image", formImage.files[0])

  if (currentId) {
    await fetch(`/wishes/${currentId}`, { method: "PATCH", body: fd })
  } else {
    await fetch("/wishes", { method: "POST", body: fd })
  }

  createModal.classList.remove("is-open")
  modal.classList.remove("is-open")
  load()
}

async function load() {
  const r = await fetch("/wishes")
  const data = await r.json()
  grid.innerHTML = ""
  empty.hidden = data.length > 0

  data.forEach(w => {
    const card = document.createElement("article")
    card.className = "card"
    card.innerHTML = `
      <div class="card__img">
        <img src="/${w.image_path}">
      </div>
      <div class="card__title">${w.title}</div>
    `
    card.onclick = () => openWish(w.id)
    grid.appendChild(card)
  })
}

async function openWish(id) {
  const r = await fetch(`/wishes/${id}`)
  const w = await r.json()
  currentId = id

  modalImg.src = "/" + w.image_path
  modalTitle.textContent = w.title
  modalLink.textContent = w.link || ""

  modal.classList.add("is-open")
}

load()
