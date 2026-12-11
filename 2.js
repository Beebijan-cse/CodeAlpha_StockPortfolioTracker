
const STOCKS = {
    TCS:      { name: "Tata Consultancy Services", price: 3500 },
    INFY:     { name: "Infosys Limited",           price: 1800 },
    WIPRO:    { name: "Wipro Limited",             price: 550 },
    RELIANCE: { name: "Reliance Industries",       price: 1500 },
    HDFC:     { name: "HDFC Bank",                 price: 1700 }
};

const KEY = "equityflow-portfolio";
const $ = id => document.getElementById(id);
const inr = n => new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR" }).format(n);
let portfolio = JSON.parse(localStorage.getItem(KEY)) || [];



function save() {
    localStorage.setItem(KEY, JSON.stringify(portfolio));
}

function toast(message, type = "success") {
    const t = document.createElement("div");
    t.className = "toast" + (type === "error" ? " error" : "");
    t.textContent = message;
    $("toastContainer").appendChild(t);
    setTimeout(() => t.remove(), 3000);
}

function refreshIcons() {
    if (window.lucide) lucide.createIcons();
}

/* ---------- Rendering ---------- */

function render() {
    let invested = 0, totalShares = 0;

    $("portfolioTableBody").innerHTML = portfolio.map(h => {
        const s = STOCKS[h.symbol];
        const value = h.quantity * s.price;
        invested += value;
        totalShares += h.quantity;

        return `
        <tr>
            <td>
                <div class="stock-name-cell">
                    <div class="table-stock-logo">${h.symbol.slice(0, 2)}</div>
                    <div>
                        <span class="table-stock-name">${s.name}</span>
                        <span class="table-stock-symbol">${h.symbol}</span>
                    </div>
                </div>
            </td>
            <td>${inr(s.price)}</td>
            <td>${h.quantity}</td>
            <td>${inr(value)}</td>
            <td>
                <div class="action-buttons">
                    <button class="action-btn delete" data-delete="${h.symbol}" title="Remove">
                        <i data-lucide="trash-2"></i>
                    </button>
                </div>
            </td>
        </tr>`;
    }).join("");

    $("totalInvestment").textContent = inr(invested);
    $("portfolioTotal").textContent = inr(invested);
    $("totalStocks").textContent = portfolio.length;
    $("totalShares").textContent = totalShares;
    $("emptyPortfolio").style.display = portfolio.length ? "none" : "block";

    refreshIcons();
}



function updateModalDescription() {
    const symbol = $("stockSelect").value;
    $("modalDescription").textContent = symbol
        ? `Sample price: ${inr(STOCKS[symbol].price)} per share.`
        : "Enter the stock and quantity you want to add.";
}

function openModal(symbol = "") {
    $("stockSelect").value = symbol;
    $("quantityInput").value = "";
    updateModalDescription();
    $("stockModal").classList.add("show");
    $("stockModal").setAttribute("aria-hidden", "false");
    $("quantityInput").focus();
}

function closeModal() {
    $("stockModal").classList.remove("show");
    $("stockModal").setAttribute("aria-hidden", "true");
    $("stockForm").reset();
    updateModalDescription();
}



function addStock(e) {
    e.preventDefault();
    const symbol = $("stockSelect").value;
    const quantity = parseInt($("quantityInput").value, 10);

    if (!STOCKS[symbol]) {
        toast("Please choose a stock.", "error");
        return;
    }
    if (!(quantity > 0)) {
        toast("Enter a valid number of shares.", "error");
        return;
    }

    const existing = portfolio.find(h => h.symbol === symbol);
    if (existing) {
        existing.quantity += quantity;
    } else {
        portfolio.push({ symbol, quantity });
    }

    save();
    render();
    closeModal();
    toast(`${quantity} share(s) of ${symbol} added.`);
}

function deleteStock(symbol) {
    if (!confirm(`Remove ${symbol} from your portfolio?`)) return;
    portfolio = portfolio.filter(h => h.symbol !== symbol);
    save();
    render();
    toast(`${symbol} removed.`);
}

function exportCSV() {
    if (!portfolio.length) {
        toast("Nothing to export yet.", "error");
        return;
    }

    const rows = [
        ["Symbol", "Name", "Price", "Quantity", "Investment Value"],
        ...portfolio.map(h => {
            const s = STOCKS[h.symbol];
            return [h.symbol, s.name, s.price, h.quantity, h.quantity * s.price];
        })
    ];

    const csv = rows
        .map(r => r.map(v => `"${String(v).replace(/"/g, '""')}"`).join(","))
        .join("\n");

    const url = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" }));
    const a = document.createElement("a");
    a.href = url;
    a.download = "equityflow-portfolio.csv";
    a.click();
    URL.revokeObjectURL(url);
    toast("CSV exported.");
}



document.addEventListener("click", e => {
    const t = e.target;

    if (t.closest("#exploreStocksBtn, #emptyAddBtn")) return openModal();
    if (t.closest("#exportCsvBtn")) return exportCSV();
    if (t.closest("#closeModalBtn, #cancelModalBtn")) return closeModal();
    if (t.id === "stockModal") return closeModal();

    const explore = t.closest(".stock-add-btn");
    if (explore) return openModal(explore.dataset.symbol);

    const del = t.closest("[data-delete]");
    if (del) return deleteStock(del.dataset.delete);
});

$("stockForm").addEventListener("submit", addStock);
$("stockSelect").addEventListener("change", updateModalDescription);

document.addEventListener("keydown", e => {
    if (e.key === "Escape" && $("stockModal").classList.contains("show")) closeModal();
});


render();