import { HttpInterceptorFn } from '@angular/common/http';

export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const authReq = req.clone({
    setHeaders: {
      Authorization: 'Bearer mock-token-supplier-SUP001',
      'X-Supplier-Id': 'SUP001',
    },
  });
  return next(authReq);
};
