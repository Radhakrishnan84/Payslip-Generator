(function(){
  const form = document.getElementById('payslipForm');
  if(!form) return;

  const earnIds = ['id_basic','id_hra','id_allowances','id_bonus'];
  const dedIds  = ['id_pf','id_esi','id_professional_tax','id_tds','id_other_deductions'];

  const get = id => {
    const el = document.getElementById(id);
    return el ? parseFloat(el.value || 0) : 0;
  };
  const setTxt = (id, v) => {
    const el = document.getElementById(id);
    if (el) el.textContent = Number(v).toFixed(2);
  };

  function recalc(){
    const earnings = earnIds.reduce((s,i)=>s+get(i),0);
    const deductions = dedIds.reduce((s,i)=>s+get(i),0);
    const net = earnings - deductions;
    setTxt('earnings', earnings);
    setTxt('deductions', deductions);
    setTxt('net', net);
  }

  [...earnIds, ...dedIds].forEach(id=>{
    const el = document.getElementById(id);
    if (el) { el.addEventListener('input', recalc); el.addEventListener('change', recalc); }
  });
  recalc();
})();
