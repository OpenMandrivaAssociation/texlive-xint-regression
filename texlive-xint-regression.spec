%global tl_name xint-regression
%global tl_revision 77909

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1.3
Release:	%{tl_revision}.1
Summary:	Classic regressions, with xint
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/xint-regression
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xint-regression.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xint-regression.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
A package for determining classical regressions (linear, quadratic,
cubic, exponential, etc.) with calculations performed by xint. Results
(raw or rounded) can be stored in customizable macros.

