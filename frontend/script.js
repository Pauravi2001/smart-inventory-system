const API = "https://smart-inventory-system-vvmt.onrender.com/";

async function addProduct() {
    const name = document.getElementById("name").value;
    const quantity = document.getElementById("qty").value;
    const price = document.getElementById("price").value;

    await fetch(API + "/product", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({name, quantity, price})
    });

    loadProducts();
}

async function loadProducts() {
    const res = await fetch(API + "/products");
    const data = await res.json();

    const list = document.getElementById("list");
    list.innerHTML = "";

    data.forEach(p => {
        const li = document.createElement("li");
        li.innerText = `${p.name} | Qty: ${p.quantity} | ₹${p.price}`;
        list.appendChild(li);
    });
}

loadProducts();