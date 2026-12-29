import { jsx as _jsx } from "react/jsx-runtime";
import { Component } from 'react';
import { Card, ErrorBox } from './kit';
/** Bitta sahifadagi xato butun panelni oq ekranga aylantirmasin: menyu joyida qoladi. */
export class Boundary extends Component {
    state = { error: null };
    static getDerivedStateFromError(error) {
        return { error };
    }
    render() {
        if (!this.state.error)
            return this.props.children;
        return (_jsx(Card, { children: _jsx(ErrorBox, { error: new Error('Sahifani ko‘rsatishda xatolik yuz berdi'), retry: () => this.setState({ error: null }) }) }));
    }
}
