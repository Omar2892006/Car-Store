document.addEventListener('DOMContentLoaded', () => {
    console.log("الواجهة الرسومية جاهزة يا عمر!");
    // حركة بسيطة عند الضغط على أي زرار
    const buttons = document.querySelectorAll('button');
    buttons.forEach(btn => {
        btn.addEventListener('click', () => {
            btn.style.opacity = '0.7';
            btn.innerText = 'جاري المعالجة...';
        });
    });
});