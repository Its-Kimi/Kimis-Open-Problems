// SPDX-License-Identifier: Apache-2.0
#include <climits>
// Independent discrete certificate. Floating point chooses arbitrary integer point weights;
// every proof-relevant inequality uses integer or GMP rational arithmetic.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <vector>
#include <gmpxx.h>
#include <omp.h>
using namespace std; using I=int64_t; using J=__int128_t;
const I S=1000000000000LL; const I TN=986269192481303LL,TD=1000000000000000LL;
struct Opt {int k; I slack;};
struct Group {int m; vector<Opt> ops;};
array<long double,8> T; array<long double,7>A,B,C; array<long double,8>P;
map<int,pair<vector<I>,vector<I>>> certs;
I target(int n){return I((J(TN)*S*n+TD-1)/TD);}
long double prim(long double x){ if(x<0)return -prim(-x);int j=0;while(j<6&&x>T[j+1])++j;auto l=T[j];return P[j]+A[j]*(x-l)+B[j]*(x*x-l*l)/2+C[j]*(x*x*x-l*l*l)/3; }
vector<I> weights(int n){vector<I>w(n);for(int x=0;x<n;x++){long double l=2.L*x/n-1,r=2.L*(x+1)/n-1;w[x]=I(floor(S*n*(prim(r)-prim(l))/2)); assert(abs(w[x])<3*S);} return w;}
// All possible full classes: the residue a lies in [0,min(m,n-m)),
// so exactly the ranks q and q+1 can occur. Use contiguous vectorized additions.
pair<I,I> maxima(const vector<I>&w,int m){int n=w.size(),q=n/m,r=n%m;I lo=LLONG_MIN,hi=LLONG_MIN;
 if(q>=2){for(int a=r;a<m;a++){I s=0;for(int x=a;x<n;x+=m)s+=w[x];lo=max(lo,s);}}
 if(r){for(int a=0;a<r;a++){I s=0;for(int x=a;x<n;x+=m)s+=w[x];hi=max(hi,s);}}
 return {lo,hi};}
bool check_stored(int n){auto it=certs.find(n);if(it==certs.end())return false;auto &[w,p]=it->second;const I D=1000000000;J sw=0,sp=0;for(auto x:w){assert(x>=0);sw+=x;}for(auto x:p){assert(x>=0);sp+=x;}if((sw-sp)*TD<J(TN)*D)return false;for(int m=1;m<n;m++){auto [lo,hi]=maxima(w,m);assert(J(m)*(max(lo,hi)-p[m-1])<=D);}return true;}
int check_profile(int n,const vector<I>&w,const vector<pair<int,int>>&sel,I sumw){I points=0,Q=0,M=0,lower=0;for(auto [m,k]:sel){points+=k;Q+=k/2;M+=I(k*k/4)*m;lower+=S*n/m;}if(points!=n)return 0;if(M>Q*(n-Q))return 1;if(lower>=target(n))return 2;mpq_class h=0;for(auto [m,k]:sel)h+=mpq_class(1,m);if(h>=mpq_class(mpz_class(TN),mpz_class(TD)))return 2;I bestsum=0;for(auto [m,k]:sel){I best=LLONG_MIN;for(int a=0;a<min(m,n-m);a++){if((n-1-a)/m+1!=k)continue;I s=0;bool ok=true;for(int j=0;j<k;j++){int x=a+j*m;if(M==Q*(n-Q)){if(j<k/2&&x>=Q)ok=false;if(j>=k-k/2&&x<n-Q)ok=false;if(k%2&&j==k/2&&(x<Q||x>=n-Q))ok=false;}s+=w[x];}if(ok)best=max(best,s);}if(best==LLONG_MIN)return 3;bestsum+=best;}if(bestsum<sumw)return 3;return -1;}
bool enumerate(int n,const vector<I>&w,const vector<Group>&g,int i,I budget,vector<pair<int,int>>&sel,int mass,I sumw,vector<int>&stats){if(i==(int)g.size()){int r=check_profile(n,w,sel,sumw);if(r<0)return false;stats[r]++;return true;}for(auto o:g[i].ops){if(o.slack>=budget||mass+o.k>n)continue;if(o.k)sel.emplace_back(g[i].m,o.k);if(!enumerate(n,w,g,i+1,budget-o.slack,sel,mass+o.k,sumw,stats))return false;if(o.k)sel.pop_back();}return true;}
int verify(int n){if(check_stored(n))return 1;auto w=weights(n);I sw=accumulate(w.begin(),w.end(),I(0)),base=0;vector<Group> groups;for(int m=1;m<n;m++){int q=n/m,r=n%m;auto [lo,hi]=maxima(w,m);I c=S*n/m;Group g{m,{{0,0}}};if(q>=2)g.ops.push_back({q,c-lo});if(r)g.ops.push_back({q+1,c-hi});I z=0;for(auto o:g.ops)z=min(z,o.slack);base+=z;for(auto &o:g.ops)o.slack-=z;groups.push_back(move(g));}I budget=target(n)-sw-base;if(budget<=0)return 2;vector<Group> var;vector<pair<int,int>> fixed;int mass=0;for(auto &g:groups){g.ops.erase(remove_if(g.ops.begin(),g.ops.end(),[&](Opt o){return o.slack>=budget;}),g.ops.end());assert(!g.ops.empty());if(g.ops.size()==1){auto o=g.ops[0];assert(o.slack==0);if(o.k){mass+=o.k;fixed.emplace_back(g.m,o.k);}}else var.push_back(move(g));}if(mass>n)return 3;int goal=n-mass;vector<I>dp(goal+1,budget),next(goal+1,budget);dp[0]=0;for(auto &g:var){fill(next.begin(),next.end(),budget);for(auto o:g.ops)for(int j=o.k;j<=goal;j++)next[j]=min(next[j],dp[j-o.k]+o.slack);dp.swap(next);}if(dp[goal]>=budget)return 3;vector<int> stats(4);bool ok=enumerate(n,w,var,0,budget,fixed,mass,sw,stats);
 #pragma omp critical
 {cerr<<"profile length "<<n<<" vars "<<var.size()<<" tested "<<stats[1]+stats[2]+stats[3]<<" status "<<ok<<"\n";}return ok?4:0;}
int main(){ifstream f("coeffs.txt");for(auto &x:T)f>>x;for(auto &x:A)f>>x;for(auto &x:B)f>>x;for(auto &x:C)f>>x;P[0]=0;for(int j=0;j<7;j++){auto l=T[j],r=T[j+1];P[j+1]=P[j]+A[j]*(r-l)+B[j]*(r*r-l*l)/2+C[j]*(r*r*r-l*l*l)/3;}ifstream in("certs.txt");int size;in>>size;while(size--){int n;in>>n;vector<I>w(n),p(n-1);for(auto &x:w)in>>x;for(auto &x:p)in>>x;certs.emplace(n,make_pair(w,p));}array<int,5> cnt{};
 #pragma omp parallel for schedule(dynamic,4)
 for(int n=2;n<=4000;n++){int s=verify(n);assert(s>0);
 #pragma omp atomic
 cnt[s]++;
 if(n%500==0){
 #pragma omp critical
 {cerr<<"reached length "<<n<<"\n";}}}
 cout<<"PASS 3999 lengths: stored "<<cnt[1]<<" direct "<<cnt[2]<<" rank DP "<<cnt[3]<<" profiles "<<cnt[4]<<"\n";}
