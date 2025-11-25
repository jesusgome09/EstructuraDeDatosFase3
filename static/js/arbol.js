async function fetchTree() {
  try {
    const res = await fetch("/arbol/data", { cache: "no-store" });
    return await res.json();
  } catch (err) {
    console.error(err);
    return null;
  }
}

function drawNode(ctx, x, y, value) {
  ctx.beginPath();
  ctx.arc(x, y, 20, 0, Math.PI * 2);
  ctx.fillStyle = "#009688";
  ctx.fill();
  ctx.stroke();
  ctx.fillStyle = "white";
  ctx.textAlign = "center";
  ctx.font = "14px Segoe UI";
  ctx.fillText(value, x, y + 5);
}

function drawTreeRec(ctx, node, x, y, sep) {
  if (!node) return;

  drawNode(ctx, x, y, node.valor);

  if (node.izq) {
    ctx.beginPath();
    ctx.moveTo(x, y + 20);
    ctx.lineTo(x - sep, y + 80 - 20);
    ctx.stroke();
    drawTreeRec(ctx, node.izq, x - sep, y + 80, sep / 1.4);
  }

  if (node.der) {
    ctx.beginPath();
    ctx.moveTo(x, y + 20);
    ctx.lineTo(x + sep, y + 80 - 20);
    ctx.stroke();
    drawTreeRec(ctx, node.der, x + sep, y + 80, sep / 1.4);
  }
}

async function drawTreeFromServer() {
  const canvas = document.getElementById("canvas");
  const ctx = canvas.getContext("2d");
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  const data = await fetchTree();
  if (!data || Object.keys(data).length === 0) return;

  drawTreeRec(ctx, data, canvas.width / 2, 40, 180);
}
