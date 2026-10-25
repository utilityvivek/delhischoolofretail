// Business details shown on the contact, policy and footer areas.
// Fill these in once; every page picks them up. Empty values stay hidden,
// so nothing half-finished shows on the site.
//
// Razorpay checks these before approving payments: use the same legal name
// and address as on your PAN / GST / bank account.
export const BUSINESS = {
  brand: 'Delhi School of Retail',
  website: 'delhischoolofretail.com',
  legalName: '',          // e.g. 'ABC Learning Private Limited' or the proprietor's name
  address: '',            // registered or operating address, one line
  phone: '',              // support phone, e.g. '+91 98xxx xxxxx'
  hours: 'Monday to Saturday, 10am to 6pm IST',
  gstin: '',              // if registered for GST
  grievanceOfficer: '',   // name of the Grievance Officer (privacy and consumer complaints)
  emails: {
    hello: 'hello@delhischoolofretail.com',       // learners, payments, refunds
    partners: 'partners@delhischoolofretail.com', // campus hiring, team training
    privacy: 'privacy@delhischoolofretail.com',   // data requests, grievances
    teach: 'teach@delhischoolofretail.com'        // instructors
  }
};

/**
 * Fill [data-biz="key"] elements (text or mailto links) and hide any
 * [data-biz-if="key"] block whose value is empty.
 */
export function fillBusiness(root = document) {
  const get = (key) => key.split('.').reduce((o, k) => (o == null ? '' : o[k]), BUSINESS) || '';
  root.querySelectorAll('[data-biz]').forEach(el => {
    const v = get(el.dataset.biz);
    if (el.tagName === 'A' && el.dataset.biz.startsWith('emails.')) { el.href = `mailto:${v}`; el.textContent = v; }
    else if (el.tagName === 'A' && el.dataset.biz === 'phone') { el.href = `tel:${v.replace(/[^\d+]/g, '')}`; el.textContent = v; }
    else el.textContent = v;
  });
  root.querySelectorAll('[data-biz-if]').forEach(el => {
    el.hidden = !el.dataset.bizIf.split(' ').every(k => get(k));
  });
}
